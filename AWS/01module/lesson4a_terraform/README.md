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

## Class 5: remote state and network (Week 9)

| Date (local) | Time zone | Bucket name (account number blurred) | State key | VPC ID | NAT gateway ID | Resources added (8.4) | Resources destroyed (8.5) | Screenshots |
|---|---|---|---|---|---|---|---|---|
| 2026-12-25 | Australia/Adelaide (ACDT, UTC+10:30) | `seir-tfstate-XXXXXXXXXXXX-chewbacca01` | `class5/terraform.tfstate` | `vpc-0417b015facf95d73` | `nat-0802b5be6e0d57d99` | 17 | 18 | See below |

| Screenshot | Shows |
|---|---|
| [`tf_bootstrap.jpg`](screenshots/tf_bootstrap.jpg) | State bucket created (5 added), versioning enabled |
| [`tf_migrate.jpg`](screenshots/tf_migrate.jpg) | State moved to S3, plan exit code 0 |
| [`tf_network_apply.jpg`](screenshots/tf_network_apply.jpg) | 17 added, 18 resources in state, outputs |
| [`tf_network_console.jpg`](screenshots/tf_network_console.jpg) | `app1` resource map |
| [`tf_destroy.jpg`](screenshots/tf_destroy.jpg) | 18 destroyed, empty state, NAT gateway deleted, no Elastic IPs |

Network plan: [`network-plan-1798167515.txt`](class5/network-plan-1798167515.txt). Procedure: [`runbook_week9.md`](runbook_week9.md).

## 21 runs

| Run | Date | Resource | Name | CIDR | Plan file | Plan | Destroyed | Screenshot |
|-----|------|----------|------|------|-----------|------|-----------|------------|
| 01 | 2026-12-19 | `aws_vpc.run01` | run01 | 10.182.0.0/16 | [`tfplan-1797644883.txt`](class5/class5_21runs/runs/run01/tfplan-1797644883.txt) | 18 to add | Yes, 18 destroyed | [`run01_resource_map.jpg`](class5/class5_21runs/runs/run01/run01_resource_map.jpg) |
| 02 | 2026-12-19 | `aws_vpc.run02` | run02 | 10.183.0.0/16 | [`tfplan-1797647788.txt`](class5/class5_21runs/runs/run02/tfplan-1797647788.txt) | 18 to add | Yes, 18 destroyed | [`run02_resource_map.jpg`](class5/class5_21runs/runs/run02/run02_resource_map.jpg) |
| 03 | 2026-12-19 | `aws_vpc.run03` | run03 | 10.184.0.0/16 | [`tfplan-1797648799.txt`](class5/class5_21runs/runs/run03/tfplan-1797648799.txt) | 18 to add | Yes, 18 destroyed | [`run03_resource_map.jpg`](class5/class5_21runs/runs/run03/run03_resource_map.jpg) |
| 04 | 2026-12-19 | `aws_vpc.run04` | run04 | 10.185.0.0/16 | [`tfplan-1797649461.txt`](class5/class5_21runs/runs/run04/tfplan-1797649461.txt) | 18 to add | Yes, 18 destroyed | [`run04_resource_map.jpg`](class5/class5_21runs/runs/run04/run04_resource_map.jpg) |
| 05 | 2026-12-19 | `aws_vpc.run05` | run05 | 10.186.0.0/16 | [`tfplan-1797650186.txt`](class5/class5_21runs/runs/run05/tfplan-1797650186.txt) | 18 to add | Yes, 18 destroyed | [`run05_resource_map.jpg`](class5/class5_21runs/runs/run05/run05_resource_map.jpg) |
| 06 | 2026-12-19 | `aws_vpc.run06` | run06 | 10.187.0.0/16 | [`tfplan-1797650733.txt`](class5/class5_21runs/runs/run06/tfplan-1797650733.txt) | 18 to add | Yes, 18 destroyed | [`run06_resource_map.jpg`](class5/class5_21runs/runs/run06/run06_resource_map.jpg) |
| 07 | 2026-12-23 | `aws_vpc.run07` | run07 | 10.188.0.0/16 | [`tfplan-1798006683.txt`](class5/class5_21runs/runs/run07/tfplan-1798006683.txt) | 18 to add | Yes, 18 destroyed | [`run07_resource_map.jpg`](class5/class5_21runs/runs/run07/run07_resource_map.jpg) |
| 08 | 2026-12-23 | `aws_vpc.run08` | run08 | 10.189.0.0/16 | [`tfplan-1798007954.txt`](class5/class5_21runs/runs/run08/tfplan-1798007954.txt) | 18 to add | Yes, 18 destroyed | [`run08_resource_map.jpg`](class5/class5_21runs/runs/run08/run08_resource_map.jpg) |
| 09 | 2026-12-23 | `aws_vpc.run09` | run09 | 10.190.0.0/16 | [`tfplan-1798008641.txt`](class5/class5_21runs/runs/run09/tfplan-1798008641.txt) | 18 to add | Yes, 18 destroyed | [`run09_resource_map.jpg`](class5/class5_21runs/runs/run09/run09_resource_map.jpg) |
| 10 | 2026-12-23 | `aws_vpc.run10` | run10 | 10.191.0.0/16 | [`tfplan-1798009215.txt`](class5/class5_21runs/runs/run10/tfplan-1798009215.txt) | 18 to add | Yes, 18 destroyed | [`run10_resource_map.jpg`](class5/class5_21runs/runs/run10/run10_resource_map.jpg) |
| 11 | 2026-12-23 | `aws_vpc.run11` | run11 | 10.192.0.0/16 | [`tfplan-1798009744.txt`](class5/class5_21runs/runs/run11/tfplan-1798009744.txt) | 18 to add | Yes, 18 destroyed | [`run11_resource_map.jpg`](class5/class5_21runs/runs/run11/run11_resource_map.jpg) |
| 12 | 2026-12-23 | `aws_vpc.run12` | run12 | 10.193.0.0/16 | [`tfplan-1798010486.txt`](class5/class5_21runs/runs/run12/tfplan-1798010486.txt) | 18 to add | Yes, 18 destroyed | [`run12_resource_map.jpg`](class5/class5_21runs/runs/run12/run12_resource_map.jpg) |
| 13 | 2026-12-23 | `aws_vpc.run13` | run13 | 10.194.0.0/16 | [`tfplan-1798011127.txt`](class5/class5_21runs/runs/run13/tfplan-1798011127.txt) | 18 to add | Yes, 18 destroyed | [`run13_resource_map.jpg`](class5/class5_21runs/runs/run13/run13_resource_map.jpg) |
| 14 | 2026-12-23 | `aws_vpc.run14` | run14 | 10.195.0.0/16 | [`tfplan-1798011678.txt`](class5/class5_21runs/runs/run14/tfplan-1798011678.txt) | 18 to add | Yes, 18 destroyed | [`run14_resource_map.jpg`](class5/class5_21runs/runs/run14/run14_resource_map.jpg) |
| 15 | 2026-12-24 | `aws_vpc.run15` | run15 | 10.196.0.0/16 | [`tfplan-1798070934.txt`](class5/class5_21runs/runs/run15/tfplan-1798070934.txt) | 18 to add | Yes, 18 destroyed | [`run15_resource_map.jpg`](class5/class5_21runs/runs/run15/run15_resource_map.jpg) |
| 16 | 2026-12-24 | `aws_vpc.run16` | run16 | 10.197.0.0/16 | [`tfplan-1798071506.txt`](class5/class5_21runs/runs/run16/tfplan-1798071506.txt) | 18 to add | Yes, 18 destroyed | [`run16_resource_map.jpg`](class5/class5_21runs/runs/run16/run16_resource_map.jpg) |
| 17 | 2026-12-24 | `aws_vpc.run17` | run17 | 10.198.0.0/16 | [`tfplan-1798072005.txt`](class5/class5_21runs/runs/run17/tfplan-1798072005.txt) | 18 to add | Yes, 18 destroyed | [`run17_resource_map.jpg`](class5/class5_21runs/runs/run17/run17_resource_map.jpg) |
| 18 | 2026-12-24 | `aws_vpc.run18` | run18 | 10.199.0.0/16 | [`tfplan-1798076447.txt`](class5/class5_21runs/runs/run18/tfplan-1798076447.txt) | 18 to add | Yes, 18 destroyed | [`run18_resource_map.jpg`](class5/class5_21runs/runs/run18/run18_resource_map.jpg) |
| 19 | 2026-12-24 | `aws_vpc.run19` | run19 | 10.200.0.0/16 | [`tfplan-1798076962.txt`](class5/class5_21runs/runs/run19/tfplan-1798076962.txt) | 18 to add | Yes, 18 destroyed | [`run19_resource_map.jpg`](class5/class5_21runs/runs/run19/run19_resource_map.jpg) |
| 20 | 2026-12-24 | `aws_vpc.run20` | run20 | 10.201.0.0/16 | [`tfplan-1798077443.txt`](class5/class5_21runs/runs/run20/tfplan-1798077443.txt) | 18 to add | Yes, 18 destroyed | [`run20_resource_map.jpg`](class5/class5_21runs/runs/run20/run20_resource_map.jpg) |
| 21 | 2026-12-24 | `aws_vpc.run21` | run21 | 10.202.0.0/16 | [`tfplan-1798077992.txt`](class5/class5_21runs/runs/run21/tfplan-1798077992.txt) | 18 to add | Yes, 18 destroyed | [`run21_resource_map.jpg`](class5/class5_21runs/runs/run21/run21_resource_map.jpg) |

## Checklist

| Item | File | Done? |
|---|---|---|
| Maarek SAA Section 12 (Amazon S3 Introduction) quiz | [`maarek_section12_quiz.jpg`](screenshots/maarek_section12_quiz.jpg) | Yes |
| Maarek SAA Section 13 (Advanced Amazon S3) quiz | [`maarek_section13_quiz.jpg`](screenshots/maarek_section13_quiz.jpg) | Yes |
| Udemy Terraform certification course, Sections 3–4 | `screenshots/Udemy_TFCert_Sections3-4.jpg` | No |
| Udemy AWS Terraform course, Section 2 (videos 10–16) and Section 3 | `screenshots/Udemy_AWSTF_Sections2-3.jpg` | No |
| Week 7, including BAM_7.1–7.7 | [`lesson4_vpc`](../lesson4_vpc/README.md) | Yes |
| Terraform prerequisite check, every check passing | [`tf_prereq_check.jpg`](screenshots/tf_prereq_check.jpg) | Yes |
| Terraform build: apply, state list, state show | [`tf_apply.jpg`](screenshots/tf_apply.jpg) | Yes |
| VPC `app1` in the console, `eu-west-1` | [`tf_vpc_console.jpg`](screenshots/tf_vpc_console.jpg) | Yes |
| Terraform build evidence table (7.4) | in this README | Yes |
| Notes: What Terraform did | [`lesson4a_notes.md`](lesson4a_notes.md) | Yes |
| Class 5: S3 bucket bootstrapped | [`tf_bootstrap.jpg`](screenshots/tf_bootstrap.jpg) | Yes |
| Class 5: state migrated to S3, exit code 0 | [`tf_migrate.jpg`](screenshots/tf_migrate.jpg) | Yes |
| Class 5: files 2–5 applied, 18 resources | [`tf_network_apply.jpg`](screenshots/tf_network_apply.jpg), [`tf_network_console.jpg`](screenshots/tf_network_console.jpg) | Yes |
| Class 5: network destroyed with a reviewed plan | [`tf_destroy.jpg`](screenshots/tf_destroy.jpg) | Yes |
| Class 5 evidence table (8.6) | in this README | Yes |
| Notes: Remote state and the network | [`lesson4a_notes.md`](lesson4a_notes.md) | No |
| 21 deployments: resource map and plan text for each run | [`runs`](class5/class5_21runs/runs/) | Yes |
| 21 deployments evidence table (10.5) | in this README | Yes |
| Notes: 21 runs | [`lesson4a_notes.md`](lesson4a_notes.md) | No |
| Terraform interview quiz (12 questions) | `terraform_interview_YourNameHere.txt` | No |
| BAM_8.1: my own VPC built, checked and destroyed | [`BAM_8.1.jpg`](screenshots/BAM_8.1.jpg) | Yes |
| Notes: My own VPC (BAM_8.1) | [`lesson4a_notes.md`](lesson4a_notes.md) | Yes |

- **Week 7 folder on GitHub:** https://github.com/Rastamonk01/SEIR_Foundations/tree/main/AWS/01module/lesson4_vpc
- **Week 7 and Week 8 items finished:** Week 7 VPC lab and BAM_7.1–7.7; Week 8 `app1` Terraform build, notes and BAM_8.1.
- **Change control ticket key (BAM_9.4, extra credit):** not attempted.
- **Prerequisite script:** every check passed in the run on 14 Dec 2026 ([screenshot](screenshots/tf_prereq_check.jpg)).
- **Class VPC ID (`app1`):** `vpc-0417b015facf95d73`.
- **Class network:** destroyed on 25 Dec 2026, including the NAT gateway. The S3 state bucket is kept.
- **BAM_8.1 practice VPC:** `10.182.0.0/16`, destroyed on 14 Dec 2026 (`Resources: 1 destroyed`).

## Code

[`class5/00-auth.tf`](class5/00-auth.tf) and [`class5/01-vpc.tf`](class5/01-vpc.tf). The state file and `.terraform/` are not committed. Week 9 added `2-Subnets.tf`, `3-IGW.tf`, `4-NAT.tf`, `5-Route.tf` and `outputs.tf` to `class5/`. The class network, including `app1`, was destroyed on 2026-12-25. The S3 state bucket is kept.
