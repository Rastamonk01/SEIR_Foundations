# Runbook: Build the Class VPC with Terraform (Lesson 4A)

This runbook covers two separate Terraform folders:

| Folder       | Resource       | CIDR            | `Name` tag  | Lifetime                              |
|--------------|----------------|-----------------|-------------|---------------------------------------|
| `class5/`    | `aws_vpc.app1` | `10.32.0.0/16`  | `app1`      | **Keep it** for the next class        |
| `bam8_mine/` | `aws_vpc.mine` | `10.182.0.0/16` | `BAM8_mine` | Build, check, destroy (BAM 8.1 extra) |

Both use region `eu-west-1`, the AWS profile `default`, AWS provider `~> 3.0` and the tag `Owner = Chewbacca` (from `default_tags`). Each VPC is the only resource: no subnets, gateways or instances.

**Run in:** Git Bash, from the `lesson4a_terraform` folder.
**Cost:** a VPC on its own has no hourly charge.

> 🛑 **Never run `terraform destroy` in `class5/`** until the class is finished with `app1`.

---

## 1. Preflight

```bash
whoami && date
terraform version          # needs 1.15 or newer (last run: 1.17.3)
aws --version
aws sts get-caller-identity --profile default
```

✅ The identity is the account you expect.
📸 Blank out your account ID in screenshots.

**First-time setup only:** the class provides a [prerequisite check script](https://raw.githubusercontent.com/aaron-dm-mcdonald/class8-notes/refs/heads/main/terraform/terraform-basics/assets/check.sh). It can update Terraform and write a `.gitignore`, so download it and read it before you run it.

```bash
curl -o /tmp/check.sh https://raw.githubusercontent.com/aaron-dm-mcdonald/class8-notes/refs/heads/main/terraform/terraform-basics/assets/check.sh
less /tmp/check.sh
bash /tmp/check.sh
```

✅ It ends with `SUCCESS: All operations completed successfully!`

---

## 2. Check what already exists

Terraform only knows about what is in the folder's `terraform.tfstate`. That file is **not in Git**, so a fresh clone or another computer starts with no state and would build a second VPC.

```bash
aws ec2 describe-vpcs --region eu-west-1 --profile default \
  --filters "Name=tag:Owner,Values=Chewbacca" \
  --query 'Vpcs[].{Id:VpcId,Cidr:CidrBlock,Name:Tags[?Key==`Name`]|[0].Value}' --output table
ls class5/terraform.tfstate
```

| `app1` in AWS? | State file? | Do this                                                     |
|----------------|-------------|-------------------------------------------------------------|
| Yes            | Yes         | Normal. Section 3; the plan should show **No changes**      |
| No             | No          | First build. Section 3; the plan should show **1 to add**   |
| Yes            | No          | **Don't apply.** Import it first (section 6)                |
| No             | Yes         | It was deleted outside Terraform. The plan will recreate it |

---

## 3. Build or check the class VPC

```bash
cd class5
terraform init
terraform fmt -check
terraform validate
terraform plan
```

✅ `init` installs AWS provider 3.x (last run: 3.76.1). `validate` reports success.

**Read the plan before you continue.** It should show either `Plan: 1 to add, 0 to change, 0 to destroy` or `No changes`.

🛑 Stop if it shows anything to **change** or **destroy**.

If there is something to add:

```bash
terraform apply            # read the plan again, then type: yes
```

✅ `Apply complete! Resources: 1 added, 0 changed, 0 destroyed.`

---

## 4. Verify

```bash
terraform state list                  # aws_vpc.app1 only
terraform state show aws_vpc.app1     # note the id, cidr_block and tags_all
terraform plan                        # No changes
cd ..
```

In the console: **region Europe (Ireland) → VPC → Your VPCs → `app1` → Tags tab**.

| Check   | Expected                           |
|---------|------------------------------------|
| CIDR    | `10.32.0.0/16`                     |
| Tags    | `Name = app1`, `Owner = Chewbacca` |
| Default | No                                 |

📸 Take one of the apply result with `state show`, and one of the console **Tags** tab. The Resource map tab doesn't show tags.

Record the VPC ID in [README.md](README.md).

---

## 5. BAM 8.1: build and destroy your own VPC

The separate folder has its own state, so destroying here can't touch `app1`.

```bash
cd bam8_mine
pwd                        # must end in /bam8_mine
terraform init
terraform validate
terraform plan             # 1 to add
terraform apply            # type: yes
terraform state show aws_vpc.mine
```

📸 Screenshot the state, then destroy:

```bash
pwd                        # check again: /bam8_mine
terraform plan -destroy    # only aws_vpc.mine, 1 to destroy
terraform destroy          # type: yes
terraform state list       # prints nothing
cd ..
```

✅ `Destroy complete! Resources: 1 destroyed.` and an empty state list.

📸 Screenshot the destroy result and the empty list.

---

## 6. Recover a lost state file

If `app1` exists but `class5/terraform.tfstate` is gone, connect the existing VPC to the code. Get its ID from the command in section 2.

```bash
cd class5
terraform init
terraform import aws_vpc.app1 vpc-XXXXXXXXXXXXXXXXX
terraform plan             # should show No changes
cd ..
```

---

## 7. Teardown of the class VPC (only when the class is done)

```bash
cd class5
terraform plan -destroy    # only aws_vpc.app1
terraform destroy          # type: yes
terraform state list       # prints nothing
cd ..
```

If AWS returns `DependencyViolation`, something was added to the VPC (a subnet, gateway or security group). Remove it first, then run `destroy` again.

---

## 8. Troubleshooting

| Symptom                                    | Fix                                                                    |
|--------------------------------------------|------------------------------------------------------------------------|
| `No configuration files`                   | You're in the wrong folder. `cd class5` or `cd bam8_mine`              |
| `Inconsistent dependency lock file`        | Run `terraform init`                                                   |
| `Unsupported Terraform Core version`       | Upgrade Terraform to 1.15 or newer                                     |
| `failed to get shared config profile`      | Run `aws configure` to set up the `default` profile                    |
| `UnauthorizedOperation`                    | The profile's user lacks EC2/VPC permissions                           |
| `VpcLimitExceeded`                         | Delete an unused VPC of your own in `eu-west-1`                        |
| Plan shows **1 to add**, but `app1` exists | State is missing. Don't apply; see section 6                           |
| `Error acquiring the state lock`           | Another Terraform run is using this folder. Let it finish              |
| VPC not visible in the console             | Switch the console region to Europe (Ireland)                          |
| `terraform fmt -check` lists a file        | Run `terraform fmt`                                                    |

---

## 9. Safety rules

- Never commit `terraform.tfstate`, `terraform.tfstate.backup` or `.terraform/`. State can contain sensitive values.
- Never edit or delete a state file by hand.
- Never put access keys in `.tf` files. The provider uses your CLI profile.
- Don't use `-auto-approve`. Read the plan first.
