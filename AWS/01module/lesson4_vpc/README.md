# Draw the Map Before You Build the City: Lesson 4 VPC

## Design → Build → Prove → Tear Down

![AWS VPC](https://img.shields.io/badge/AWS-VPC_us--east--1-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white)
![CIDR](https://img.shields.io/badge/VPC-10.182.0.0%2F16-blue?style=for-the-badge)
![RFC 1918](https://img.shields.io/badge/RFC_1918-Class_A_Private-6554C0?style=for-the-badge)
![Subnets](https://img.shields.io/badge/Subnets-3_Public_|_6_Private-yellow?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Complete-success?style=for-the-badge)

Applied Cloud & Platform Engineering, Lesson 4: I designed my own VPC (`10.182.0.0/16`), built it by hand in the console, and ran the class EC2 lab in each of its three public subnets to prove where every instance landed.

> **Goal:** Write a network plan someone else could build from a text file, then build it, prove it, and tear it down.

---

## File Structure

```text
SEIR_Foundations/
└── AWS/
    └── 01module/
        └── lesson4_vpc/
            ├── screenshots/
            │   ├── maarek_section27_quiz.jpg
            │   ├── screenshot_group/public_subnet_a.jpg, _b.jpg, _c.jpg
            │   ├── binary_game_high_score.jpg
            │   └── BAM_7.1.jpg … BAM_7.7.jpg
            ├── network_architecture_KoffiA.txt
            ├── subnetting_practice_KoffiA.txt
            ├── lesson4_notes.md
            └── README.md
```

---

## My network

**Person:** KA (Koffi A)
**Time zone:** Australia/Adelaide (ACDT, UTC+10:30)
**VPC CIDR and region:** `10.182.0.0/16` in `us-east-1` (N. Virginia)

| Tier      | us-east-1a (A) | us-east-1b (B) | us-east-1c (C) | Internet route? |
|-----------|----------------|----------------|----------------|-----------------|
| Public    | 10.182.1.0/24  | 10.182.2.0/24  | 10.182.3.0/24  | Yes (via IGW)   |
| Private 1 | 10.182.11.0/24 | 10.182.12.0/24 | 10.182.13.0/24 | No              |
| Private 2 | 10.182.21.0/24 | 10.182.22.0/24 | 10.182.23.0/24 | No              |

Each /24 has 256 addresses, and **251 are AWS-usable** (.4 to .254). The full plan and "Why I designed it this way" are in [network_architecture_KoffiA.txt](network_architecture_KoffiA.txt).

---

## Class EC2 lab in my VPC

| Instance | Date (local) | Time zone          | AZ         | Public subnet (from my design) | Private IPv4 | VPC ID                | Instance ID         | Public IPv4 DNS                            | Screenshot                                                                | Terminated? |
|----------|--------------|--------------------|------------|--------------------------------|--------------|-----------------------|---------------------|--------------------------------------------|---------------------------------------------------------------------------|-------------|
| A        | 2026-12-12   | Australia/Adelaide | us-east-1a | 10.182.1.0/24                  | 10.182.1.67  | vpc-04975d30cfbff14fd | i-086719f493d4ceaad | ec2-3-233-238-220.compute-1.amazonaws.com  | [`public_subnet_a.jpg`](screenshots/screenshot_group/public_subnet_a.jpg) | Yes         |
| B        | 2026-12-12   | Australia/Adelaide | us-east-1b | 10.182.2.0/24                  | 10.182.2.241 | vpc-04975d30cfbff14fd | i-0ce9c1e4d0c0f8e33 | ec2-3-82-193-166.compute-1.amazonaws.com   | [`public_subnet_b.jpg`](screenshots/screenshot_group/public_subnet_b.jpg) | Yes         |
| C        | 2026-12-12   | Australia/Adelaide | us-east-1c | 10.182.3.0/24                  | 10.182.3.50  | vpc-04975d30cfbff14fd | i-0ee54542acf02ac61 | ec2-44-220-150-249.compute-1.amazonaws.com | [`public_subnet_c.jpg`](screenshots/screenshot_group/public_subnet_c.jpg) | Yes         |

All three instances are t2.small, launched at 15:21, 15:24 and 15:25 ACDT on 12 Dec with key pair `balerica-keypair` and security group `balerica-sg-wk7`. All three rows share the **same VPC ID**, `vpc-04975d30cfbff14fd`, and every private IP is inside the matching public /24 from my design. Instance list: [running](screenshots/screenshot_group/public_subnet_a-b-c_running.jpg) and [terminated](screenshots/screenshot_group/public_subnet_a-b-c_terminated.jpg). [lesson4_notes.md](lesson4_notes.md) describes how I placed each instance.

---

## Evidence checklist

| Item                                                    | File                                                                                                                                                                      | Done? |
|---------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|
| Bahga section 2.6                                       | —                                                                                                                                                                         | Yes   |
| `RFC_1918_Explanation.md`                               | —                                                                                                                                                                         | Yes   |
| Maarek SAA Section 27                                   | [`screenshots/maarek_section27_quiz.jpg`](screenshots/maarek_section27_quiz.jpg)                                                                                          | Yes   |
| Subnet Mask - Explained video                           | —                                                                                                                                                                         | Yes   |
| Professor Messer Network+ 1.6 and 1.7                   | —                                                                                                                                                                         | Yes   |
| Network architecture                                    | [`network_architecture_KoffiA.txt`](network_architecture_KoffiA.txt)                                                                                                      | Yes   |
| Class EC2 lab in my VPC: port 80, one per public subnet | [`a`](screenshots/screenshot_group/public_subnet_a.jpg), [`b`](screenshots/screenshot_group/public_subnet_b.jpg), [`c`](screenshots/screenshot_group/public_subnet_c.jpg) | Yes   |
| EC2 instance table                                      | in this README                                                                                                                                                            | Yes   |
| Notes: how I put each EC2 in a different subnet         | [`lesson4_notes.md`](lesson4_notes.md)                                                                                                                                    | Yes   |
| Cisco Binary Game                                       | [`screenshots/binary_game_high_score.jpg`](screenshots/binary_game_high_score.jpg)                                                                                        | Yes   |
| Subnetting practice (20 questions)                      | [`subnetting_practice_KoffiA.txt`](subnetting_practice_KoffiA.txt)                                                                                                        | Yes   |

- **My binary game high score:** 9500 (level 4)
- **Subnetting practice: first-try score and the one that took longest:** 16 / 20. Longest: Q.C2
- **My VPC CIDR and region:** `10.182.0.0/16` in `us-east-1`
- **The hardest part of the design:** The hardest part was getting the bit calculations right, and I made mistakes at first. I got better with practice and familiarity.

---

## Cleanup

**12 Dec run:** I terminated the three instances in the table above, then removed `balerica-vpc` with `delete_balerica_vpc.sh`. An AWS check on 13 Dec showed only the default VPC left in us-east-1.

**4 Dec build:**

I terminated all three instances, deleted the NAT gateway that the "VPC and more" wizard had added (`nat-1cbc4851adfe204cc`, now **Deleted**), and checked **EC2 → Volumes** and **Elastic IPs** (both empty). Then I deleted `balerica-vpc-ka-vpc` (`vpc-018e0cab0ab0a68e3`), which the console confirmed along with **19 other resources** (subnets, route tables, IGW, S3 endpoint and security group). **VPC → Your VPCs** now shows only my default VPC.

---

## What I learned

- A CIDR is a promise: `/16` for the city, `/24` for each street, and 5 addresses on every street belong to AWS.
- A good addressing scheme is readable. `10.182.12.50` tells you the tier (private 1) and the AZ (b) without opening the console.
- A subnet only becomes "public" through its route table (`0.0.0.0/0 → IGW`) plus a public IP on the instance.
