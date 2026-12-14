# BAM_7 Jira items: as built in Jira

Space: **SEIR-Net_KoffiA** (Scrum, team-managed, Estimation → Story points ON)
Plan: `10.182.0.0/16` in us-east-1 (from `network_architecture_KoffiA.txt`)

Keys, statuses and points below were checked against Jira on 14 Dec 2026. Stories `SN-2` to `SN-4`, tasks `SN-5` to `SN-18` are **Done**. The epic `SN-1` and the change request `SN-19` are still **To Do**.

In Jira the summaries are `Epic-Net_01`, `Epic-Story_01` to `03` and `Epic-Task_01` to `13`; the full names below are in each ticket description.

---

## Epic `SN-1` (no story points)

**Summary:** `Build us-east-1 VPC (10.182.0.0/16)`

**Description:**
Build my Balerica network in us-east-1 from network_architecture_KoffiA.txt: one VPC (10.182.0.0/16), one Internet Gateway, 3 public subnets and 6 private subnets across us-east-1a, 1b and 1c, plus a public and a private route table. Done when the console Resource map matches the plan exactly, the screenshots are taken, and everything has been deleted again.

---

## Stories (Parent = the epic)

| Key  | Summary                                                                                                                                         | Points |
|------|-------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| SN-2 | As the public tier, I need 3 public subnets in 3 AZs with a route to the internet so the web servers can be reached and survive an AZ outage    | 3      |
| SN-3 | As the application tier (Private 1), I need 3 private subnets in 3 AZs with no internet route so the app is protected and survives an AZ outage | 3      |
| SN-4 | As the data tier (Private 2), I need 3 private subnets in 3 AZs with no internet route so the database is isolated and survives an AZ outage    | 3      |

**SN-2 description:** The public tier uses 10.182.1.0/24, 10.182.2.0/24 and 10.182.3.0/24 in us-east-1a/b/c, associated with balerica-public-rt (0.0.0.0/0 → IGW) and with auto-assign public IPv4 ON. Done when all three subnets are Available, use balerica-public-rt, and an EC2 in each one serves the port 80 page.

**SN-3 description:** Private tier 1 uses 10.182.11.0/24, 10.182.12.0/24 and 10.182.13.0/24 in us-east-1a/b/c, associated with balerica-private-rt (local route only), with auto-assign public IPv4 OFF. Done when all three subnets are Available and associated with balerica-private-rt.

**SN-4 description:** Private tier 2 uses 10.182.21.0/24, 10.182.22.0/24 and 10.182.23.0/24 in us-east-1a/b/c, associated with balerica-private-rt (local route only), with auto-assign public IPv4 OFF. Done when all three subnets are Available and associated with balerica-private-rt.

---

## Tasks (Parent = the epic, every one gets points)

### Shared and route tables

| Key  | Summary                                                    | Points | Description                                                                                                                                                                                                                                                    |
|------|------------------------------------------------------------|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SN-5 | `[Shared] VPC balerica-vpc-ka — 10.182.0.0/16 — us-east-1` | 1      | Create the VPC "VPC only" with IPv4 CIDR 10.182.0.0/16 (65,536 addresses) in us-east-1, then turn on DNS hostnames under Actions → Edit VPC settings. Done when the VPC shows Available with DNS hostnames Enabled.                                            |
| SN-6 | `[Shared] Internet Gateway balerica-igw-ka`                | 1      | Create the Internet Gateway balerica-igw-ka and attach it to balerica-vpc-ka. Done when its state shows Attached to balerica-vpc-ka.                                                                                                                           |
| SN-7 | `[Public] Route table balerica-public-rt`                  | 2      | Create balerica-public-rt in balerica-vpc-ka with routes 10.182.0.0/16 → local and 0.0.0.0/0 → balerica-igw-ka, and associate it with public-a, public-b and public-c. Done when the Routes tab shows both routes and all three public subnets are associated. |
| SN-8 | `[Private] Route table balerica-private-rt`                | 1      | Create balerica-private-rt in balerica-vpc-ka with only the 10.182.0.0/16 → local route (no 0.0.0.0/0), and associate it with all six private subnets. Done when the Routes tab shows only local and all six private subnets are associated.                   |

### Subnets (1 point each)

| Key   | Summary                                                      | Description                                                                                                                                                                                                                            |
|-------|--------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SN-9  | `[Public] Subnet public-a — 10.182.1.0/24 — us-east-1a`      | CIDR 10.182.1.0/24, mask 255.255.255.0, AZ us-east-1a. 256 total, 251 AWS usable (10.182.1.4–10.182.1.254). Route table balerica-public-rt. Auto-assign public IP ON. Done when the subnet shows Available with this route table.      |
| SN-10 | `[Public] Subnet public-b — 10.182.2.0/24 — us-east-1b`      | CIDR 10.182.2.0/24, mask 255.255.255.0, AZ us-east-1b. 256 total, 251 AWS usable (10.182.2.4–10.182.2.254). Route table balerica-public-rt. Auto-assign public IP ON. Done when the subnet shows Available with this route table.      |
| SN-11 | `[Public] Subnet public-c — 10.182.3.0/24 — us-east-1c`      | CIDR 10.182.3.0/24, mask 255.255.255.0, AZ us-east-1c. 256 total, 251 AWS usable (10.182.3.4–10.182.3.254). Route table balerica-public-rt. Auto-assign public IP ON. Done when the subnet shows Available with this route table.      |
| SN-12 | `[Private1] Subnet private1-a — 10.182.11.0/24 — us-east-1a` | CIDR 10.182.11.0/24, mask 255.255.255.0, AZ us-east-1a. 256 total, 251 AWS usable (10.182.11.4–10.182.11.254). Route table balerica-private-rt. Auto-assign public IP OFF. Done when the subnet shows Available with this route table. |
| SN-13 | `[Private1] Subnet private1-b — 10.182.12.0/24 — us-east-1b` | CIDR 10.182.12.0/24, mask 255.255.255.0, AZ us-east-1b. 256 total, 251 AWS usable (10.182.12.4–10.182.12.254). Route table balerica-private-rt. Auto-assign public IP OFF. Done when the subnet shows Available with this route table. |
| SN-14 | `[Private1] Subnet private1-c — 10.182.13.0/24 — us-east-1c` | CIDR 10.182.13.0/24, mask 255.255.255.0, AZ us-east-1c. 256 total, 251 AWS usable (10.182.13.4–10.182.13.254). Route table balerica-private-rt. Auto-assign public IP OFF. Done when the subnet shows Available with this route table. |
| SN-15 | `[Private2] Subnet private2-a — 10.182.21.0/24 — us-east-1a` | CIDR 10.182.21.0/24, mask 255.255.255.0, AZ us-east-1a. 256 total, 251 AWS usable (10.182.21.4–10.182.21.254). Route table balerica-private-rt. Auto-assign public IP OFF. Done when the subnet shows Available with this route table. |
| SN-16 | `[Private2] Subnet private2-b — 10.182.22.0/24 — us-east-1b` | CIDR 10.182.22.0/24, mask 255.255.255.0, AZ us-east-1b. 256 total, 251 AWS usable (10.182.22.4–10.182.22.254). Route table balerica-private-rt. Auto-assign public IP OFF. Done when the subnet shows Available with this route table. |
| SN-17 | `[Private2] Subnet private2-c — 10.182.23.0/24 — us-east-1c` | CIDR 10.182.23.0/24, mask 255.255.255.0, AZ us-east-1c. 256 total, 251 AWS usable (10.182.23.4–10.182.23.254). Route table balerica-private-rt. Auto-assign public IP OFF. Done when the subnet shows Available with this route table. |

**Totals:** 3 stories (9 points) + 13 tasks (5 + 9 = 14 points) = **23 points**. With the change request (2) and teardown ticket (1), the space totals **26 points**.

---

## BAM_7.3: Change request `SN-19`

**Summary:** `CR: Build us-east-1 VPC 10.182.0.0/16`
**Parent:** `SN-1` · **Label:** `change-request` · **Points:** 2 · **Due:** 1 Dec 2026 · **Link:** blocks → `SN-5` · **Status:** To Do

**Description:**

```text
WHAT IS CHANGING
Create one new VPC, balerica-vpc-ka (10.182.0.0/16), in us-east-1 with an Internet Gateway, 3 public subnets and 6 private subnets (two private tiers) across us-east-1a, 1b and 1c, plus one public and one private route table.
Note: this change request was written on 13 Dec 2026, after the lab had been built and torn down.

WHY
This is the network for the Balerica bank lab: public subnets host the class EC2 web pages, and the private tiers are where the application and data layers will live, isolated from the internet and spread across 3 AZs to survive an AZ outage.

IMPLEMENTATION PLAN
1. SN-5: VPC 10.182.0.0/16, enable DNS hostnames
2. SN-6: Internet Gateway, attach to the VPC
3. SN-9 to SN-11: public-a/b/c (10.182.1.0/24, 10.182.2.0/24, 10.182.3.0/24), auto-assign public IP ON
4. SN-7: public route table, 0.0.0.0/0 -> Internet Gateway, associate public-a/b/c
5. SN-12 to SN-17: private1 (10.182.11-13.0/24) and private2 (10.182.21-23.0/24), auto-assign OFF
6. SN-8: private route table, local only, associate all 6 private subnets
7. Security group (HTTP 80 and SSH 22 from My IP only), launch 1 EC2 in each public subnet

VALIDATION PLAN
- Resource map shows 1 VPC, 9 subnets (3 per AZ), 2 custom route tables, 1 IGW, and no NAT gateway
- Every subnet CIDR and AZ matches network_architecture_KoffiA.txt
- 0.0.0.0/0 -> IGW appears only on balerica-public-rt; balerica-private-rt has only local
- http://<Public IPv4 DNS> of each EC2 shows a private IP in 10.182.1.x / 2.x / 3.x, the matching AZ, and the same VPC ID

ROLLBACK PLAN
1. Terminate all EC2 instances and wait for Terminated
2. Check EC2 -> Volumes and Elastic IPs are empty
3. Delete the VPC (Actions -> Delete VPC), which also removes its subnets, route tables, IGW and security group
4. Confirm VPC -> Your VPCs shows only the default VPC, and NAT gateways shows none Available

RISK AND COST
- The VPC, subnets, route tables, IGW and security groups have no hourly charge.
- No NAT gateway or Elastic IP, so no hourly charge. (Lesson learned: the "VPC and more" wizard adds a NAT gateway, so I build with "VPC only".)
- The EC2 instances bill per second while running, so I terminate them as soon as the screenshots are done.
- Risk: a security group open to 0.0.0.0/0; mitigated by allowing My IP only.
- Risk: deleting the VPC while instances still exist fails with DependencyViolation; mitigated by terminating instances first.

APPROVER
Tim Wolliston (approval pending on this ticket)
```

**Review (in the ticket comments, 13 Dec 2026):** Tim asked why the VPC is a /16 rather than a /20 or /24, and which subnet the NAT gateway sits in. I answered that the smallest VPC that keeps my layout is a /19, that I kept the class /16 for room to grow, and that my design has no NAT gateway. Tim then commented **APPROVED – Tim Wolliston – 12 Dec 2026**.

---

## BAM_7.5: Teardown ticket `SN-18`

**Summary:** `Teardown: no lab VPCs left in my AWS account`
**Parent:** `SN-1` · **Label:** `teardown` · **Due:** 1 Dec 2026 · **Points:** 1 · **Status:** Done

**Description:**

```text
WHY: A forgotten lab keeps billing (EC2 instances, NAT gateways, Elastic IPs).
DONE WHEN: no lab VPCs, running instances, NAT gateways or Elastic IPs remain.
```

**Comment (13 Dec 2026, 1:22 PM ACDT):**
> Checked 13 Dec 2026, 01:22 PM ACDT, us-east-1: deleted balerica-vpc (vpc-04dcb139954794610) earlier today. Only the default VPC remains. No pending, running or stopped instances, no pending or available NAT gateways, no Elastic IPs and no EBS volumes.

---

## BAM_7.6: Script import (space `SEIR-NetCode_KoffiA`, key `SNK`)

`vpc_to_jira.py` was run once on 13 Dec 2026 and created the epic `SNK-1` and the tasks `SNK-2` to `SNK-15`.
