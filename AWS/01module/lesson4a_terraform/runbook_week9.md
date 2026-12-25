# Runbook: Week 9, Remote State, Network and 21 Runs (Lesson 4A)

How to build, check and destroy. [runbook.md](runbook.md) covers Week 8. Its rule to keep `app1` no longer applies: this week's procedure destroys it.

| Folder | Builds | State | Lifetime |
|--------|--------|-------|----------|
| `class5/bootstrap_state/` | S3 bucket for state (5 resources) | Local | **Keep** |
| `class5/` | `app1` network (18 resources) | S3, key `class5/terraform.tfstate` | Destroy after checking |
| `class5/class5_21runs/` | `runNN` network (18 resources) | Local | Destroy after every run |

**Run in:** Git Bash. Region `eu-west-1`. Start in `lesson4a_terraform`:

```bash
L="$PWD"
whoami && date
aws sts get-caller-identity
```

💸 The NAT gateway and Elastic IP bill by the hour. Build and destroy in one sitting.

---

## 1. Outputs and state backup

```bash
cd "$L/class5"
terraform fmt -check && terraform validate
terraform plan                   # no resource changes
terraform output                 # vpc_id, vpc_cidr (after an apply)
```

While state is still local, back it up outside the repo:

```bash
mkdir -p "$HOME/terraform-state-backups"
cp terraform.tfstate "$HOME/terraform-state-backups/class5-before-s3.tfstate"
```

## 2. State bucket (first time only)

If the bucket already exists, skip to section 3.

```bash
cd "$L/class5/bootstrap_state"
cp terraform.tfvars.example terraform.tfvars     # set student_id
terraform init
terraform plan -out=bootstrap.tfplan             # 5 to add
terraform apply bootstrap.tfplan
aws s3api get-bucket-versioning --bucket "$(terraform output -raw bucket_name)"   # Enabled
```

## 3. Move state to S3

`A-backend.tf` is not in Git, because the bucket name contains the account number. On a fresh clone, create it from the [class file](https://raw.githubusercontent.com/BalericaAI/tf_demo/main/class5/class5_tonight/lesson_files/A-backend.tf) and put in your bucket name.

```bash
BUCKET=$(cd "$L/class5/bootstrap_state" && terraform output -raw bucket_name)
cd "$L/class5"
terraform init -migrate-state    # yes only if it copies local state to your bucket
aws s3api head-object --bucket "$BUCKET" --key class5/terraform.tfstate
terraform plan -detailed-exitcode; echo "exit code: $?"      # 0
```

If the state is already in S3, run `terraform init` only.

🛑 Never use `-force-copy`, `-reconfigure`, `state push` or `import` here.

## 4. Build the network

```bash
cd "$L/class5"
terraform validate
terraform plan -out=network.tfplan
terraform show -no-color network.tfplan > "network-plan-$(date +%s).txt"
terraform apply network.tfplan
terraform state list             # 18 lines
terraform output
```

| State before | Plan shows |
|--------------|------------|
| `app1` already exists | 17 to add |
| Everything destroyed | 18 to add |

📸 `tf_network_apply.jpg` and `tf_network_console.jpg` (**app1 → Resource map**). Note the NAT gateway ID.

## 5. Destroy the network

```bash
pwd                              # /class5, NOT bootstrap_state
terraform plan -destroy -out=destroy.tfplan
terraform show destroy.tfplan    # 18 to destroy, no S3 bucket
terraform apply destroy.tfplan
terraform state list             # prints nothing
aws ec2 describe-nat-gateways --region eu-west-1 --query 'NatGateways[].State'   # deleted
aws ec2 describe-addresses --region eu-west-1 --query 'Addresses[].PublicIp'     # []
```

📸 `tf_destroy.jpg`.

---

## 6. The 21 runs

At most 7 runs a day. Run NN uses `10.(181+NN).0.0/16`.

```bash
cd "$L/class5/class5_21runs"
terraform init
terraform state list             # must print nothing
PLAN="tfplan-$(date +%s)"
terraform plan -out="$PLAN.plan"                  # 18 to add
terraform show -no-color "$PLAN.plan" > "$PLAN.txt"
terraform apply "$PLAN.plan"
terraform state list             # 18 lines
```

📸 **VPC → runNN → Resource map**, with the clock. Then:

```bash
terraform destroy                # type yes: 18 destroyed
terraform state list             # empty
RUN=01                           # this run's number
mkdir -p "runs/run$RUN" && mv "$PLAN.txt" "runs/run$RUN/"
rm "$PLAN.plan"
```

Save the screenshot as `runs/runNN/runNN_resource_map.jpg` and add the README row.

Rename only after the destroy:

```bash
n=2                              # the NEXT run number
sed -i "s/$(printf 'run%02d' $((n-1)))/$(printf 'run%02d' $n)/g; s/10\.$((180+n))\./10.$((181+n))./g" *.tf
grep -h 'resource "aws_vpc"\|cidr_block = "10' 1-VPC.tf
```

---

## 7. Troubleshooting

| Symptom | Fix |
|---------|-----|
| `Backend initialization required` | Run `terraform init` |
| `Error acquiring the state lock` | Let the other run finish |
| Plan wants to create a VPC that exists | Stop. State is not the one you expect |
| `VpcLimitExceeded` | Check the last run was destroyed |
| NAT gateway still `deleting` | Wait a minute and check again |

## 8. Before you push

```bash
cd "$L"
git status --short --untracked-files=all .
git ls-files -co --exclude-standard . | grep -E 'tfstate|\.tfvars$|plan$|\.terraform/|A-backend'   # nothing
git ls-files -co --exclude-standard . | grep -E '\.(tf|txt|md|sh|py)$' | tr '\n' '\0' | xargs -0 grep -nE '\b[0-9]{12}\b'
```

Check screenshots by eye for account numbers.
