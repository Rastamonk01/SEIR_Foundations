# Lesson 4A: Lesson 4 VPC, Then Terraform It

**Person:** KA (Koffi A)
**Module 1, Lesson 4A (Week 8):** rebuild the class VPC `aws_vpc.app1` with Terraform.

## Evidence table

| Item                 | Result                                                        |
|----------------------|---------------------------------------------------------------|
| Date                 | 2026-12-14                                                    |
| Time zone            | Australia/Adelaide (ACDT, UTC+10:30)                          |
| Region               | `eu-west-1` (Europe, Ireland)                                 |
| VPC ID               | `vpc-0417b015facf95d73`                                       |
| CIDR                 | `10.32.0.0/16`                                                |
| Tags                 | `Name = app1`, `Owner = Chewbacca`                            |
| Terraform version    | 1.17.3                                                        |
| AWS provider version | 3.76.1 (`~> 3.0`)                                             |
| Apply result         | `Apply complete! Resources: 1 added, 0 changed, 0 destroyed.` |
| State list           | `aws_vpc.app1` only                                           |

## Screenshots

| Screenshot                                               | Shows                                                     |
|----------------------------------------------------------|-----------------------------------------------------------|
| [`tf_prereq_check.jpg`](screenshots/tf_prereq_check.jpg) | Prerequisite check, all checks passed                     |
| [`tf_apply.jpg`](screenshots/tf_apply.jpg)               | Apply result, `state list` and `state show aws_vpc.app1`  |
| [`tf_vpc_console.jpg`](screenshots/tf_vpc_console.jpg)   | `app1` in the console with VPC ID, CIDR and tags          |
| [`BAM_8.1.jpg`](screenshots/BAM_8.1.jpg)                 | Extra credit: my own VPC shown, destroyed and state empty |

## Checklist

- [x] Week 7, including BAM_7.1 to 7.7 (teardown ticket due date set to 8 Dec)
- [x] Terraform prerequisite check
- [x] Terraform build (files 0 and 1)
- [x] Console screenshot
- [x] Notes: [`lesson4a_notes.md`](lesson4a_notes.md)

## Code

[`class5/00-auth.tf`](class5/00-auth.tf) and [`class5/01-vpc.tf`](class5/01-vpc.tf). The state file and `.terraform/` are not committed. The class VPC and its state are kept for the next class.
