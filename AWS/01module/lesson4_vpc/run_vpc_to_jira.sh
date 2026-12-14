#!/usr/bin/env bash
# run_vpc_to_jira.sh — BAM_7.6 from your own computer (Git Bash in VS Code, macOS, Linux).
#
# Runs the course's vpc_to_jira.py WITHOUT an EC2 instance:
#   Step 0  tools     find Python 3.8+, create .venv, install requests + python-dotenv
#   Step 1  files     check_my_vpc.py, vpc_to_jira.py and .env in this folder
#   Step 2  plan      check_my_vpc.py must print PLAN OK
#   Step 3  dry run   prints the tickets, creates nothing
#   Step 4  verify    checks Jira access and shows the space name, creates nothing
#   Step 5  create    asks you to type the space key, then creates the tickets ONCE
#
# Usage:
#   bash run_vpc_to_jira.sh --project SNK                     # region defaults to us-east-1
#   bash run_vpc_to_jira.sh --project SNK --region us-east-1
#   bash run_vpc_to_jira.sh --project SNK --dry-run-only      # stop after the dry run
#
# .env (same folder, never committed) needs only:
#   JIRA_SITE_URL=https://your-site.atlassian.net
#   JIRA_EMAIL=you@example.com
#   JIRA_API_TOKEN=your-token
#
# Run-once guard: vpc_to_jira.py writes vpc-jira-import.json as it creates
# tickets. If that file exists, this script stops. Never delete it to rerun.

set -Eeuo pipefail

PROJECT=""
REGION="us-east-1"
DRY_ONLY=0
STATE_FILE="vpc-jira-import.json"
VENV=".venv"

say()  { printf '\n\033[1;36m==> %s\033[0m\n' "$*"; }
ok()   { printf '    \033[32mOK\033[0m  %s\n' "$*"; }
die()  { printf '\n\033[1;31mSTOP:\033[0m %s\n' "$*" >&2; exit 1; }
trap 'die "line $LINENO failed: $BASH_COMMAND"' ERR

# ---------- arguments -------------------------------------------------------
while [[ $# -gt 0 ]]; do
  case "$1" in
    --project)      PROJECT="${2:-}"; shift 2 ;;
    --region)       REGION="${2:-}";  shift 2 ;;
    --dry-run-only) DRY_ONLY=1;       shift ;;
    -h|--help)      sed -n '2,24p' "$0"; exit 0 ;;
    *)              die "unknown option: $1 (try --help)" ;;
  esac
done
[[ -n "$PROJECT" ]] || die "give your NetCode space key, e.g. --project SNK"
[[ "$PROJECT" =~ ^[A-Z][A-Z0-9]{1,9}$ ]] || die "--project must be a Jira key like SNK (capitals and digits)"
[[ "$REGION" =~ ^[a-z]{2}(-[a-z]+)+-[0-9]$ ]] || die "--region looks wrong: $REGION (e.g. us-east-1)"

cd "$(dirname "$0")"

# Windows consoles default to cp1252; the scripts print characters like — and └─
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8

# ---------- time proof --------------------------------------------------------
say "Time proof (show your computer's clock in the screenshot too)"
whoami && date

# ---------- Step 0: tools -----------------------------------------------------
say "Step 0 — tools"
PY=""
for cand in "python3" "python" "py -3"; do
  # shellcheck disable=SC2086
  if $cand -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)' >/dev/null 2>&1; then
    PY="$cand"; break
  fi
done
[[ -n "$PY" ]] || die "Python 3.8+ not found. Install it from python.org (tick 'Add python.exe to PATH'), then reopen VS Code."
# shellcheck disable=SC2086
ok "Python: $($PY --version 2>&1) ($PY)"

if [[ ! -d "$VENV" ]]; then
  # shellcheck disable=SC2086
  $PY -m venv "$VENV" || die "could not create $VENV"
  ok "created $VENV"
fi
if [[ -x "$VENV/Scripts/python.exe" ]]; then VPY="$VENV/Scripts/python.exe"   # Windows
elif [[ -x "$VENV/bin/python" ]];      then VPY="$VENV/bin/python"            # macOS / Linux
else die "$VENV has no python; delete the $VENV folder and run again"; fi
"$VPY" -m pip install --quiet --disable-pip-version-check requests python-dotenv \
  || die "pip install failed (check your internet connection)"
ok "requests + python-dotenv installed in $VENV"

# ---------- Step 1: files -----------------------------------------------------
say "Step 1 — files in $(pwd)"
for f in check_my_vpc.py vpc_to_jira.py .env; do
  [[ -f "$f" ]] || die "$f is missing from this folder"
  if grep -q $'\r' "$f"; then
    die "$f has Windows (CRLF) line endings. In VS Code: click 'CRLF' in the bottom bar, choose 'LF', save."
  fi
  ok "$f"
done
for v in JIRA_SITE_URL JIRA_EMAIL JIRA_API_TOKEN; do
  grep -qE "^${v}=.+" .env || die ".env is missing a value for $v"
done
ok ".env has JIRA_SITE_URL, JIRA_EMAIL, JIRA_API_TOKEN (values not shown)"
if [[ -d .git ]] || git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  if ! git check-ignore -q .env; then
    die ".env is NOT git-ignored here. Add '.env' to .gitignore before continuing."
  fi
  ok ".env is git-ignored"
fi

# ---------- Step 2: plan ------------------------------------------------------
say "Step 2 — plan check (check_my_vpc.py)"
"$VPY" check_my_vpc.py || die "plan failed: fix check_my_vpc.py first"

# ---------- Step 3: dry run ---------------------------------------------------
say "Step 3 — dry run (creates nothing)"
"$VPY" vpc_to_jira.py --project "$PROJECT" --region "$REGION" --dry-run \
  || die "dry run failed (see the message above)"
[[ $DRY_ONLY -eq 1 ]] && { say "Stopped after the dry run (--dry-run-only)."; exit 0; }

# ---------- Step 4: verify ----------------------------------------------------
say "Step 4 — verify Jira access (creates nothing)"
"$VPY" vpc_to_jira.py --project "$PROJECT" --region "$REGION" --verify \
  || die "Jira check failed (see the message above). Nothing was created."

# ---------- Step 5: create (once) ----------------------------------------------
say "Step 5 — create the tickets"
if [[ -f "$STATE_FILE" ]]; then
  die "$STATE_FILE already exists: this plan was already imported. Check Jira. Never delete the file to rerun."
fi
printf '    This creates 1 Epic + tasks in space \033[1m%s\033[0m. Check the space name above.\n' "$PROJECT"
read -r -p "    Type the space key ($PROJECT) to continue, anything else to cancel: " answer
[[ "$answer" == "$PROJECT" ]] || { say "Cancelled. Nothing was created."; exit 0; }

"$VPY" vpc_to_jira.py --project "$PROJECT" --region "$REGION" \
  || die "import stopped partway. Check Jira and $STATE_FILE before doing anything else."

say "Done. Screenshot this output (keys + your clock) as BAM_7.6.jpg."
echo "    Keep $STATE_FILE (it's the run-once guard; it holds only ticket keys and is safe to commit)."
