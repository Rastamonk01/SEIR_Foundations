# Runbook: Build, Prove and Tear Down the Balerica VPC (Lesson 4)

This runbook rebuilds `balerica-vpc` (`10.182.0.0/16`, us-east-1), runs one web server in each public subnet, and removes everything again.

```text
check plan ──► create_balerica_vpc.sh ──► security group + 3 EC2 ──► prove ──► terminate ──► delete_balerica_vpc.sh
```

**Run in:** Git Bash, macOS or Linux (Bash 4+, AWS CLI v2, Python 3.8+). PowerShell won't run these commands.
**Run from:** the `lesson4_vpc` folder, in **one terminal**, so the variables carry over between steps.
**Cost:** the VPC, subnets, route tables, Internet Gateway and security group have no hourly charge. The EC2 instances and their public IPv4 addresses bill while running, so finish with section 7.

---

## 0. What gets built

| Tier      | us-east-1a     | us-east-1b     | us-east-1c     | Route table            | Auto public IP |
|-----------|----------------|----------------|----------------|------------------------|----------------|
| Public    | 10.182.1.0/24  | 10.182.2.0/24  | 10.182.3.0/24  | `balerica-public-rt`   | ON             |
| Private 1 | 10.182.11.0/24 | 10.182.12.0/24 | 10.182.13.0/24 | `balerica-private1-rt` | OFF            |
| Private 2 | 10.182.21.0/24 | 10.182.22.0/24 | 10.182.23.0/24 | `balerica-private2-rt` | OFF            |

Also: DNS support and DNS hostnames on, and an Internet Gateway `balerica-igw`. Only the public route table has `0.0.0.0/0`. There is no NAT gateway.

> The script's names differ slightly from [network_architecture_KoffiA.txt](network_architecture_KoffiA.txt), which says `balerica-vpc-ka` and one shared private route table. The script creates `balerica-vpc` and one route table per private tier. Routing behaves the same.

---

## 1. Preflight

```bash
whoami && date
aws --version && bash --version | head -1
aws sts get-caller-identity
bash -n create_balerica_vpc.sh && bash -n delete_balerica_vpc.sh && echo "syntax OK"
```

✅ The identity is the account you expect, and you see `syntax OK`.
📸 `get-caller-identity` shows your account ID. Blank it out in screenshots.

**Check for a leftover state file.** The create script stops if `balerica-network.env` exists.

```bash
ls balerica-network.env* 2>/dev/null
```

If `balerica-network.env` is listed (without `.deleted.` in the name), check whether its VPC still exists:

```bash
VPC_ID=$(sed -n 's/^VPC_ID=//p' balerica-network.env)
aws ec2 describe-vpcs --region us-east-1 --vpc-ids "$VPC_ID"
```

| Result                  | Do this                                                                                                            |
|-------------------------|--------------------------------------------------------------------------------------------------------------------|
| The VPC is shown        | It is still there. Tear it down (section 7) before building again.                                                 |
| `InvalidVpcID.NotFound` | It was deleted another way. Archive the file: `mv balerica-network.env balerica-network.env.stale.$(date +%Y%m%d)` |

---

## 2. Check the plan

```bash
PYTHONUTF8=1 python check_my_vpc.py      # use python3 on macOS/Linux
```

✅ It ends with `PLAN OK`: 3 public, 6 private, 2,259 AWS-usable addresses.

🛑 **Don't build if it prints `PLAN FAILED`.**

The create script does not read this file. It builds the layout from `NETWORK_PREFIX`, so if you change the CIDRs, change both.

---

## 3. Create the network

```bash
bash create_balerica_vpc.sh
```

✅ You should see nine `tier-az: CIDR (subnet-…)` lines, a subnet table, and `Created VPC vpc-…`.

The resource IDs are saved in `balerica-network.env`. **Keep this file** until teardown: the delete script needs it.

```bash
export AWS_REGION=us-east-1
VPC_ID=$(sed -n 's/^VPC_ID=//p' balerica-network.env)
echo "$VPC_ID"
```

**Verify:**

```bash
aws ec2 describe-route-tables --filters "Name=vpc-id,Values=$VPC_ID" \
  --query 'RouteTables[].{Name:Tags[?Key==`Name`]|[0].Value,Routes:Routes[].DestinationCidrBlock|join(`, `,@),Subnets:length(Associations[?SubnetId])}' \
  --output table
```

✅ `balerica-public-rt` has `0.0.0.0/0` and 3 subnets. Each private table has only the VPC CIDR and 3 subnets. One unnamed main table has 0 subnets.

To build under another name or range: `PROJECT=name NETWORK_PREFIX=10.x bash create_balerica_vpc.sh`. The state file is then `name-network.env`, and you pass it to the delete script.

---

## 4. Security group and key pair

Create the group **inside this VPC** (one from the default VPC can't be used).

```bash
SG_ID=$(aws ec2 create-security-group --group-name balerica-sg-wk7 \
  --description "Lesson 4 web lab" --vpc-id "$VPC_ID" --query GroupId --output text)
MY_IP=$(curl -s https://checkip.amazonaws.com | tr -d '\r\n')
for port in 80 22; do
  aws ec2 authorize-security-group-ingress --group-id "$SG_ID" \
    --protocol tcp --port "$port" --cidr "$MY_IP/32"
done
```

Both ports are open to **your IP only**. Never use `0.0.0.0/0` for SSH.

Check the key pair exists:

```bash
aws ec2 describe-key-pairs --key-names balerica-keypair --query 'KeyPairs[0].KeyName'
```

If it's missing, create it under **EC2 → Key Pairs** and keep the `.pem` file outside the repo.

---

## 5. Launch one instance per public subnet

In **EC2 → Launch instance** (region us-east-1), do this three times:

| Setting               | Value                                                                                       |
|-----------------------|---------------------------------------------------------------------------------------------|
| Name                  | `balerica-public-a`, then `-b`, then `-c`                                                   |
| AMI                   | Amazon Linux 2023                                                                           |
| Type                  | t2.small                                                                                    |
| Key pair              | `balerica-keypair`                                                                          |
| VPC                   | `balerica-vpc` (**Network settings → Edit**)                                                |
| Subnet                | `balerica-public-a`, `-b` or `-c`, matching the name                                        |
| Auto-assign public IP | Enable                                                                                      |
| Security group        | Select existing: `balerica-sg-wk7`                                                          |
| User data             | Paste all of [`../00lab/script/seir_ec2_userdata.sh`](../00lab/script/seir_ec2_userdata.sh) |

The subnet you pick decides the Availability Zone.

---

## 6. Prove it

Wait for **2/2 checks passed**, then list the instances:

```bash
aws ec2 describe-instances --filters "Name=vpc-id,Values=$VPC_ID" \
  --query 'Reservations[].Instances[].{Name:Tags[?Key==`Name`]|[0].Value,Id:InstanceId,AZ:Placement.AvailabilityZone,PrivateIP:PrivateIpAddress,DNS:PublicDnsName,State:State.Name}' \
  --output table
```

Open `http://<Public DNS>` for each one. Use `http`, not `https`.

| Instance          | Private IP starts with | AZ         | VPC ID    |
|-------------------|------------------------|------------|-----------|
| balerica-public-a | `10.182.1.`            | us-east-1a | same, all |
| balerica-public-b | `10.182.2.`            | us-east-1b | same, all |
| balerica-public-c | `10.182.3.`            | us-east-1c | same, all |

📸 Take one screenshot per instance with the full address bar, plus the instance list and **VPC → Resource map**. Record the IDs in [lesson4_notes.md](lesson4_notes.md) before teardown.

---

## 7. Teardown

Order matters: **instances → security group → network**. The delete script refuses to run while instances or a custom security group are still in the VPC.

**1. Terminate the instances and wait.**

```bash
export AWS_REGION=us-east-1
VPC_ID=$(sed -n 's/^VPC_ID=//p' balerica-network.env)
IDS=$(aws ec2 describe-instances \
  --filters "Name=vpc-id,Values=$VPC_ID" "Name=instance-state-name,Values=pending,running,stopping,stopped" \
  --query 'Reservations[].Instances[].InstanceId' --output text)
echo "$IDS"        # check the list before the next command
aws ec2 terminate-instances --instance-ids $IDS
aws ec2 wait instance-terminated --instance-ids $IDS
```

**2. Delete the security group.**

```bash
SG_ID=$(aws ec2 describe-security-groups \
  --filters "Name=vpc-id,Values=$VPC_ID" "Name=group-name,Values=balerica-sg-wk7" \
  --query 'SecurityGroups[0].GroupId' --output text)
aws ec2 delete-security-group --group-id "$SG_ID"
```

**3. Delete the network.**

```bash
bash delete_balerica_vpc.sh
```

Read the account, VPC and resource list it prints. Then type `DELETE vpc-…` exactly as shown.

✅ `VPC deleted and verified. State archived: balerica-network.env.deleted.…`

**4. Confirm nothing is left.**

```bash
aws ec2 describe-vpcs --query 'Vpcs[].{Id:VpcId,Default:IsDefault}' --output table
aws ec2 describe-instances --filters "Name=instance-state-name,Values=pending,running,stopping,stopped" --query 'Reservations[].Instances[].InstanceId'
aws ec2 describe-nat-gateways --filter "Name=state,Values=pending,available" --query 'NatGateways[].NatGatewayId'
aws ec2 describe-addresses --query 'Addresses[].PublicIp'
aws ec2 describe-volumes --query 'Volumes[].VolumeId'
```

✅ Only the default VPC, and four empty lists.

---

## 8. Optional: import the plan into Jira (BAM 7.6)

Put `JIRA_SITE_URL`, `JIRA_EMAIL` and `JIRA_API_TOKEN` in `.env` in this folder (git-ignored, never commit it).

```bash
bash run_vpc_to_jira.sh --project SNK --dry-run-only   # prints the tickets, creates nothing
bash run_vpc_to_jira.sh --project SNK                  # creates them after you type the key
```

> The import already ran on 13 Dec 2026 (`SNK-1` to `SNK-15`). While `vpc-jira-import.json` exists, it refuses to create tickets again. **Don't delete that file to rerun it.**

---

## 9. Troubleshooting

| Symptom                                   | Fix                                                                                                   |
|-------------------------------------------|-------------------------------------------------------------------------------------------------------|
| `State file already exists`               | See section 1                                                                                         |
| `Named VPC already exists`                | A `balerica-vpc` is already in the region. Inspect it in the console before doing anything            |
| `Deployment stopped at line …`            | Partial resources may exist. Run `bash delete_balerica_vpc.sh`, then build again                      |
| `VpcLimitExceeded`                        | Delete an unused VPC of your own (default limit is 5 per region)                                      |
| `Dependencies found: …`                   | Remove that resource (instance, ENI, NAT gateway, endpoint, security group, network ACL), then rerun  |
| `Unrecorded subnet / route table / …`     | Something was added by hand. Check it, delete it yourself, then rerun                                 |
| `VPC identity mismatch or default VPC`    | The state file points at the wrong VPC or account. Check `aws sts get-caller-identity`                |
| `InvalidVpcID.NotFound` on teardown       | The VPC is already gone. Archive the state file (section 1)                                           |
| `$'\r': command not found`                | The script has CRLF line endings. Save it as LF in VS Code                                            |
| Web page doesn't load                     | Use `http`; wait for 2/2 checks; if your IP changed, add a new rule for it                            |
| Instance has no public DNS                | It's in a private subnet, or auto-assign public IP was off. Terminate it and relaunch                 |

---

## 10. Security rules

- Never commit or screenshot `.env`, `.pem` files or API tokens.
- Blank out your AWS account ID in screenshots.
- Don't create a NAT gateway or Elastic IP for this lab. The "VPC and more" console wizard can add a NAT gateway.
