# Lesson 4A Notes: Terraform

**Person:** KA (Koffi A)
**Date:** 2026-12-14 (Australia/Adelaide)

## What Terraform did

`terraform init` read `00-auth.tf`, downloaded the AWS provider (version 3.76.1) into `.terraform/` and recorded that version in `.terraform.lock.hcl`. `terraform plan` compared my code with what Terraform was tracking and showed **1 to add**, without changing anything in AWS. After I read the plan and typed `yes`, `terraform apply` created `aws_vpc.app1` (`vpc-0417b015facf95d73`, `10.32.0.0/16`) in `eu-west-1`. The `Name` tag came from the resource block, and the `Owner = Chewbacca` tag came from the provider's `default_tags`. State lives in `terraform.tfstate` in my `class5` folder on my computer. That file is how Terraform knows the VPC is already built, so I keep it and do not commit it. The apply succeeded; what went wrong was that my first console screenshot did not show the tags.

## Mistakes I made

- My first console screenshot showed the Resource map tab, so the tags were not visible. I retook it on the Tags tab.

## Commands I now know by heart

- `terraform init`
- `terraform fmt`
- `terraform validate`
- `terraform plan`
- `terraform apply`
- `terraform state list`
- `terraform state show aws_vpc.app1`

## BAM

**8.1:** On 14 Dec 2026 I built my own VPC with Terraform in a separate `bam8_mine` folder, checked it and destroyed it.

- **VPC ID and CIDR:** `vpc-0867c4f69452a7089`, `10.182.0.0/16`, in `eu-west-1`. The resource was `aws_vpc.mine`, with `Name = BAM8_mine`.
- **Where the `Owner` tag came from:** `default_tags` in the provider block of `00-auth.tf`. The resource block only sets `Name`, and the provider adds `Owner = Chewbacca`.
- **Why a separate folder keeps the class VPC safe:** each folder has its own configuration and state file. The state in `bam8_mine` only tracked `aws_vpc.mine`, so `terraform destroy` there could not touch `aws_vpc.app1`.
- **Result:** `Destroy complete! Resources: 1 destroyed.` and an empty `terraform state list`.

![BAM 8.1: state show, destroy and empty state list](screenshots/BAM_8.1.jpg)
