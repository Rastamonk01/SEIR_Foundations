#!/usr/bin/env python3
"""BAM_7.6 — turn your VPC plan into a Jira backlog, as code.

Reads VPC_CIDR and SUBNETS from check_my_vpc.py (same folder), checks the plan,
then creates in your Jira space:
  1 Epic   "Build <region> VPC (<cidr>)"
  1 Task   for the VPC
  1 Task   for the Internet Gateway
  1 Task   per route table (one per tier: public, private1, private2, ...)
  1 Task   per subnet, with CIDR, mask, total, AWS-usable and usable range
Every Task gets the Epic as its Parent and the label "vpc-plan".

Install:   python3 -m pip install requests python-dotenv
Configure: the SAME .env you used for jira.py (JIRA_SITE_URL, JIRA_EMAIL, JIRA_API_TOKEN)
Run:
  python3 vpc_to_jira.py --project NET --region us-west-2 --dry-run   # prints only, creates nothing
  python3 vpc_to_jira.py --project NET --region us-west-2 --verify    # checks access, creates nothing
  python3 vpc_to_jira.py --project NET --region us-west-2             # creates the tickets (ONCE)

Run-once guard: every created key is saved to vpc-jira-import.json as it is
created. If that file exists, the script refuses to run again, so you can never
import the same plan twice. If it stops partway, the file shows how far it got.
"""

import argparse
import ipaddress
import json
import os
import sys
from urllib.parse import urlparse

STATE_FILE = "vpc-jira-import.json"
LABEL = "vpc-plan"
TIMEOUT_SECONDS = 15


# ---------- the plan -------------------------------------------------------

def load_plan():
    """Import the plan from check_my_vpc.py. Importing it also RUNS its checks:
    a plan that fails (overlaps, too few subnets...) stops here, before Jira."""
    try:
        import check_my_vpc  # noqa: WPS433 — prints the plan table, exits on failure
    except ModuleNotFoundError:
        sys.exit("STOP: check_my_vpc.py (BAM_7.1) must be in this folder.")
    return check_my_vpc.VPC_CIDR, check_my_vpc.SUBNETS


def tier_of(name):
    """'private1-a' -> 'private1', 'public-b' -> 'public'."""
    return name.split("-")[0].lower()


def build_items(region, vpc_cidr, subnets):
    """Return the epic and the list of child tasks, as plain dicts. No Jira calls."""
    vpc = ipaddress.ip_network(vpc_cidr)
    epic = {
        "summary": f"Build {region} VPC ({vpc})",
        "description": (
            f"Epic for my VPC plan in {region}.\n"
            f"VPC CIDR: {vpc} (mask {vpc.netmask}, {vpc.num_addresses:,} addresses).\n"
            f"Subnets: {len(subnets)}. Source: network_architecture file + check_my_vpc.py.\n"
            "Done when every child task is built in the console and verified."
        ),
    }
    tasks = [
        {"summary": f"[VPC] Create VPC {vpc} in {region}",
         "description": f"Create the VPC with CIDR {vpc} (mask {vpc.netmask}). "
                        "Enable DNS resolution and DNS hostnames. Done when it shows as Available."},
        {"summary": "[IGW] Create and attach the Internet Gateway",
         "description": "Create one Internet Gateway and attach it to the VPC. "
                        "Done when its state is Attached."},
    ]
    tiers = sorted({tier_of(n) for n in subnets})
    for tier in tiers:
        members = ", ".join(n for n in subnets if tier_of(n) == tier)
        routes = f"{vpc} -> local"
        if tier == "public":
            routes += " ; 0.0.0.0/0 -> Internet Gateway"
        tasks.append({
            "summary": f"[RT] Create {tier} route table",
            "description": f"Routes: {routes}.\nAssociate with: {members}.\n"
                           "Done when every listed subnet shows this route table.",
        })
    for name, cidr in subnets.items():
        net = ipaddress.ip_network(cidr)
        public = tier_of(name) == "public"
        tasks.append({
            "summary": f"[Subnet] {name} — {net}",
            "description": (
                f"Tier: {tier_of(name)}.\n"
                f"CIDR: {net}  Mask: {net.netmask}\n"
                f"Total addresses: {net.num_addresses}  AWS usable: {net.num_addresses - 5}\n"
                f"Usable range: {net[4]} - {net[-2]}\n"
                f"Auto-assign public IPv4: {'ON' if public else 'OFF'}.\n"
                "Pick the AZ from my network_architecture file. "
                "Done when the subnet exists with this CIDR and the right route table."
            ),
        })
    return epic, tasks


# ---------- Jira ------------------------------------------------------------

def adf(text):
    """Jira Cloud API v3 wants descriptions in Atlassian Document Format."""
    return {"type": "doc", "version": 1, "content": [
        {"type": "paragraph", **({"content": [{"type": "text", "text": line}]} if line else {})}
        for line in str(text).splitlines() or [""]
    ]}


class Jira:
    def __init__(self, project):
        import requests  # imported here so --dry-run needs no packages
        from dotenv import load_dotenv
        load_dotenv()
        self.requests = requests
        self.site = os.getenv("JIRA_SITE_URL", "").rstrip("/")
        self.auth = (os.getenv("JIRA_EMAIL", ""), os.getenv("JIRA_API_TOKEN", ""))
        self.project = project
        host = urlparse(self.site).hostname or ""
        if not host.endswith(".atlassian.net") or host.startswith("your-site"):
            sys.exit("STOP: set JIRA_SITE_URL in .env, e.g. https://your-site.atlassian.net")
        if not all(self.auth):
            sys.exit("STOP: set JIRA_EMAIL and JIRA_API_TOKEN in .env (never in this file).")

    def call(self, method, path, payload=None):
        try:
            r = self.requests.request(
                method, f"{self.site}/rest/api/3/{path}", auth=self.auth, json=payload,
                headers={"Accept": "application/json", "Content-Type": "application/json"},
                timeout=TIMEOUT_SECONDS)
        except self.requests.RequestException as exc:
            sys.exit(f"STOP: cannot reach Jira: {exc}")
        if not r.ok:
            hint = {400: "Check the project key, and that this space has Epic and Task work types.",
                    401: "Check JIRA_EMAIL and JIRA_API_TOKEN.",
                    403: "Your token can't create work items in this space.",
                    404: "Check JIRA_SITE_URL and --project."}.get(r.status_code, "")
            # Error bodies can contain private data, so we don't print them.
            sys.exit(f"STOP: Jira HTTP {r.status_code}. {hint}")
        return r.json() if r.content else {}

    def verify(self):
        p = self.call("GET", f"project/{self.project}")
        return p.get("key"), p.get("name")

    def create(self, issue_type, item, parent=None):
        fields = {"project": {"key": self.project}, "summary": item["summary"][:255],
                  "description": adf(item["description"]),
                  "issuetype": {"name": issue_type}, "labels": [LABEL]}
        if parent:
            fields["parent"] = {"key": parent}
        key = self.call("POST", "issue", {"fields": fields}).get("key")
        if not key:
            sys.exit("STOP: Jira did not return a key.")
        return key


# ---------- main -------------------------------------------------------------

def save_state(state):
    with open(STATE_FILE, "w") as fh:
        json.dump(state, fh, indent=2)


def main():
    ap = argparse.ArgumentParser(description="Import your VPC plan into Jira (BAM_7.6)")
    ap.add_argument("--project", required=True, help="Jira space key, e.g. NET")
    ap.add_argument("--region", required=True, help="AWS region from your plan, e.g. us-west-2")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="print the tickets, create nothing")
    mode.add_argument("--verify", action="store_true", help="check Jira access, create nothing")
    args = ap.parse_args()

    vpc_cidr, subnets = load_plan()
    epic, tasks = build_items(args.region, vpc_cidr, subnets)

    if args.dry_run:
        print(f"\nDRY RUN — would create in space {args.project}: 1 Epic + {len(tasks)} Tasks\n")
        print(f"EPIC  {epic['summary']}")
        for t in tasks:
            print(f"  └─ TASK  {t['summary']}")
        print("\nNothing was created.")
        return

    jira = Jira(args.project)
    if args.verify:
        key, name = jira.verify()
        print(f"\nJira OK — space {key} ({name}). Nothing was created.")
        return

    if os.path.exists(STATE_FILE):
        sys.exit(f"STOP: {STATE_FILE} already exists — this plan was already imported. "
                 "Check Jira before doing anything else. Never delete the file just to rerun.")
    jira.verify()  # fail fast before creating anything

    state = {"project": args.project, "region": args.region, "vpc_cidr": vpc_cidr,
             "epic": None, "tasks": []}
    save_state(state)
    state["epic"] = jira.create("Epic", epic)
    save_state(state)
    print(f"\nEPIC  {state['epic']}  {epic['summary']}")
    for t in tasks:
        key = jira.create("Task", t, parent=state["epic"])
        state["tasks"].append(key)
        save_state(state)
        print(f"  └─ {key}  {t['summary']}")
    print(f"\nCreated 1 Epic + {len(state['tasks'])} Tasks. Keys saved in {STATE_FILE}.")
    print(f"Open: {jira.site}/browse/{state['epic']}")


if __name__ == "__main__":
    main()
