# Lesson 4 Notes: VPC

**Person:** KA (Koffi A)
**VPC:** `balerica-vpc`, `10.182.0.0/16`, us-east-1
**VPC ID:** `vpc-04975d30cfbff14fd`
**Date:** 2026-12-12 (Australia/Adelaide)

---

## How I put each EC2 in a different public subnet

I built `balerica-vpc` (`10.182.0.0/16`) in us-east-1 with `create_balerica_vpc.sh`. The script turns on DNS hostnames, creates the Internet Gateway, and creates the nine /24 subnets from my design. It gives the three public subnets a route table with `0.0.0.0/0` pointing to the Internet Gateway and turns on auto-assign public IPv4 for them. I then launched one instance into each public subnet: `balerica-public-a` in `10.182.1.0/24`, `balerica-public-b` in `10.182.2.0/24` and `balerica-public-c` in `10.182.3.0/24`, with key pair `balerica-keypair` and security group `balerica-sg-wk7`. Choosing a different subnet for each instance is what put them in us-east-1a, 1b and 1c. Each instance's web page showed a private IP inside its subnet, the matching AZ and the same VPC ID.

---

## Instances

| Instance              | Instance ID           | Subnet                   | Private IPv4 | Public IPv4 DNS                            | AZ         |
|-----------------------|-----------------------|--------------------------|--------------|--------------------------------------------|------------|
| A (balerica-public-a) | `i-086719f493d4ceaad` | public-a `10.182.1.0/24` | 10.182.1.67  | ec2-3-233-238-220.compute-1.amazonaws.com  | us-east-1a |
| B (balerica-public-b) | `i-0ce9c1e4d0c0f8e33` | public-b `10.182.2.0/24` | 10.182.2.241 | ec2-3-82-193-166.compute-1.amazonaws.com   | us-east-1b |
| C (balerica-public-c) | `i-0ee54542acf02ac61` | public-c `10.182.3.0/24` | 10.182.3.50  | ec2-44-220-150-249.compute-1.amazonaws.com | us-east-1c |

All three are t2.small.

📸 Screenshot: [A](screenshots/screenshot_group/public_subnet_a.jpg), [B](screenshots/screenshot_group/public_subnet_b.jpg), [C](screenshots/screenshot_group/public_subnet_c.jpg), [running](screenshots/screenshot_group/public_subnet_a-b-c_running.jpg), [terminated](screenshots/screenshot_group/public_subnet_a-b-c_terminated.jpg).

---

## Cleanup

1. Terminated all three instances.
2. Removed the VPC with `delete_balerica_vpc.sh`, which saved the archived resource file `balerica-network.env.deleted.20261212T051509Z` (3:45 PM ACDT, 12 Dec).
3. An AWS check on 13 Dec showed only the default VPC in us-east-1.

---

## Earlier build (4 Dec, console wizard)

This was my first run, in `balerica-vpc-ka-vpc` (`vpc-018e0cab0ab0a68e3`).

### How I put each EC2 in a different public subnet (console)

I built my VPC `balerica-vpc-ka-vpc` (`10.182.0.0/16`) in us-east-1 with the console's **"VPC and more"** wizard, set to my design's nine /24 subnets, and confirmed that **DNS hostnames** was enabled so each instance would get a Public IPv4 DNS name. The three public subnets match my design: `public1-us-east-1a` (`10.182.1.0/24`), `public2-us-east-1b` (`10.182.2.0/24`) and `public3-us-east-1c` (`10.182.3.0/24`). They're associated with `balerica-vpc-ka-rtb-public`, whose `0.0.0.0/0` route points to the Internet Gateway `balerica-vpc-ka-igw`, which is what makes them public. The wizard doesn't turn on auto-assign public IPv4, so I enabled it on each public subnet (**Actions → Edit subnet settings → Enable auto-assign public IPv4 address**). I created the security group `balerica-web-sg` inside my VPC, because a security group from the default VPC can't be attached to an instance in another VPC. When launching each instance, I chose the placement under **Network settings → Edit**: VPC `balerica-vpc-ka-vpc`, then subnet `public1-us-east-1a` for vpc-lab-a, `public2-us-east-1b` for vpc-lab-b and `public3-us-east-1c` for vpc-lab-c, with **Auto-assign public IP: Enable** and `balerica-web-sg` selected. I pasted `seir_ec2_userdata.sh` into Advanced details → User data, waited for **2/2 checks passed**, and opened `http://<Public IPv4 DNS>` for each one. The three pages showed private IPs `10.182.1.159`, `10.182.2.163` and `10.182.3.55`, each inside its matching subnet, in us-east-1a, 1b and 1c, all with the same VPC ID, `vpc-018e0cab0ab0a68e3`.

#### What went wrong, and how I fixed it

- **The wizard created more than my design.** "VPC and more" added a **NAT gateway** (`balerica-vpc-ka-regional-nat`), an S3 gateway endpoint, one route table per private subnet, and an extra empty route table. A NAT gateway bills by the hour and isn't in my design, and public-subnet instances don't need it, so I deleted it and checked Elastic IPs for leftovers. Next time I'll use **"VPC only"** and build each piece myself.
- **Auto-assign public IPv4 was off** on the wizard's public subnets, so I enabled it on all three before launching.
- **My first security group rules were too open.** HTTP 80 and SSH 22 were both allowed from `0.0.0.0/0`. I changed both HTTP and SSH to **My IP** (a `/32`, a single address) to follow least privilege (SEC05-BP01). I kept SSH because I launched the instances with my key pair `my-vpc2`, but only my own IP can reach port 22.
- **My first screenshot combined all three pages** with cut-off address bars, so I retook them as three separate screenshots showing the full `http://` Public IPv4 DNS.

### Instances (console)

| Instance      | Instance ID           | Subnet                  | Private IPv4 | Public IPv4 DNS                           | AZ         |
|---------------|-----------------------|-------------------------|--------------|-------------------------------------------|------------|
| A (vpc-lab-a) | `i-063d0b7e78b931102` | public1 `10.182.1.0/24` | 10.182.1.159 | ec2-44-223-97-167.compute-1.amazonaws.com | us-east-1a |
| B (vpc-lab-b) | `i-03a105f0980f6805c` | public2 `10.182.2.0/24` | 10.182.2.163 | ec2-44-211-152-6.compute-1.amazonaws.com  | us-east-1b |
| C (vpc-lab-c) | `i-03bdc866b1c5e3ab7` | public3 `10.182.3.0/24` | 10.182.3.55  | ec2-52-73-0-185.compute-1.amazonaws.com   | us-east-1c |

All three are t2.small running Amazon Linux 2023, with key pair `my-vpc2` and security group `balerica-web-sg` (`sg-01e821a32769cac03`): HTTP 80 and SSH 22 from My IP only.

### Cleanup (console)

1. Terminated all three instances (`i-063d0b7e78b931102`, `i-03a105f0980f6805c`, `i-03bdc866b1c5e3ab7`) and waited for **Terminated**.
2. Deleted the NAT gateway `nat-1cbc4851adfe204cc` (`balerica-vpc-ka-regional-nat`). Its state shows **Deleted**.
3. Checked **EC2 → Volumes** and **Elastic IPs**: nothing left. The NAT's public IP `13.216.109.120` was released with it.
4. Deleted `balerica-vpc-ka-vpc` (`vpc-018e0cab0ab0a68e3`) with **VPC → Actions → Delete VPC**. The console confirmed: *"You successfully deleted vpc-018e0cab0ab0a68e3 / balerica-vpc-ka-vpc and 19 other resources"*. That covered the 9 subnets, the route tables, the Internet Gateway, the S3 endpoint and the security group `balerica-web-sg`.
5. Confirmed that **VPC → Your VPCs** shows only one VPC: my account's **default VPC** (`vpc-0b755df40fcd9c5cc`).

**Did AWS refuse anything?** No. I deleted the dependencies in order, instances first and then the NAT gateway, so by the time I deleted the VPC nothing was still using it. If I had tried to delete the VPC while instances or the NAT gateway still had network interfaces in it, AWS would have blocked it with a *DependencyViolation* error.

---

## Study evidence

**Maarek SAA Section 27 quiz:** 23 out of 23 correct.

📸 Screenshot: [Maarek Section 27 quiz result](screenshots/maarek_section27_quiz.jpg)

**Cisco Binary Game:** high score 9500, level 4.

📸 Screenshot: [Cisco Binary Game high score](screenshots/binary_game_high_score.jpg)

---

## BAM

**7.1:** Checked my plan with `check_my_vpc.py` on 5 Dec 2026 at 08:49 ACDT, on instance `i-0ce54227df18b8ce9` (vpc-lab-a). It printed **PLAN OK**.

Script compared with my hand math (the table in `network_architecture_KoffiA.txt`):

| Check                              | My hand math              | Script                    |
|------------------------------------|---------------------------|---------------------------|
| Mask for each /24                  | 255.255.255.0             | 255.255.255.0             |
| Total addresses per subnet         | 256                       | 256                       |
| AWS usable per subnet (256 - 5)    | 251                       | 251                       |
| Usable range, for example public-a | 10.182.1.4 - 10.182.1.254 | 10.182.1.4 - 10.182.1.254 |
| Total AWS usable (9 x 251)         | 2,259                     | 2,259                     |

All nine subnets match. To test the overlap check, I deliberately set `public-b` to the same CIDR as `public-a`, and the script failed the plan with:

```text
- public-a 10.182.1.0/24 OVERLAPS public-b 10.182.1.0/24
```

The total still showed 2,259 during that test, because the script adds up each subnet without removing duplicates. The OVERLAPS line is what catches the mistake.

📸 Screenshot: [BAM 7.1: PLAN OK](screenshots/BAM_7.1.jpg) | [BAM 7.1: deliberate overlap](screenshots/BAM_7.1_overlaps.jpg)

**7.2:** Planned the build in the Jira space `SEIR-Net_KoffiA` (key `SN`): 1 epic (`SN-1`), 3 stories, one per tier (`SN-2` to `SN-4`, 3 points each), and 13 tasks (`SN-5` to `SN-17`), for 23 story points. `BAM_7.2a.jpg` was taken on 5 Dec 2026, before `SN-14` to `SN-17` had points; all four now have 1 point each in Jira.

📸 Screenshot: [BAM 7.2a: backlog](screenshots/BAM_7.2a.jpg) | [BAM 7.2b: one subnet task](screenshots/BAM_7.2b.jpg)

**7.3:** Wrote the change request `SN-19`, "CR: Build us-east-1 VPC 10.182.0.0/16", with the seven headings and a **blocks** link to my VPC task `SN-5`. I wrote it on 13 Dec 2026, after the lab had been built and torn down. Tim Wolliston reviewed it and asked why the VPC is a /16 rather than a /20 or /24, and which subnet the NAT gateway sits in. I answered that the smallest VPC that keeps my layout is a /19, that I kept the class /16 for room to grow, and that my design has no NAT gateway on purpose. Tim then wrote **APPROVED - Tim Wolliston - 12 Dec 2026**.

📸 Screenshot: [BAM 7.3a: change request SN-19](screenshots/BAM_7.3a.jpg) | [BAM 7.3b: question and approval](screenshots/BAM_7.3b.jpg)

**7.4:** Had all 9 subnets in `balerica-vpc` (`10.182.0.0/16`, `vpc-04dcb139954794610`), with one public route table and two private route tables. Took the Resource map screenshot at 1:08 PM ACDT on 13 Dec 2026, then deleted the VPC with its subnets, route tables and Internet Gateway. Only the default VPC remains in us-east-1.

📸 Screenshot: [BAM 7.4: Resource map with 9 subnets](screenshots/BAM_7.4.jpg)

**7.5:** Teardown ticket SN-18 moved to Done on 13 Dec 2026. No lab VPCs left in us-east-1.

📸 Screenshot: [BAM 7.5: SN-18 teardown ticket](screenshots/BAM_7.5.jpg)

**7.6:** Ran `vpc_to_jira.py` once, from my own computer, against the separate space `SEIR-NetCode_KoffiA` (key `SNK`) on 13 Dec 2026. It created the epic `SNK-1` and 14 tasks, `SNK-2` to `SNK-15`. The keys are saved in `vpc-jira-import.json`. The script makes one private route table ticket per tier (`SNK-4`, `SNK-5`), while my architecture file uses one shared private route table.

📸 Screenshot: [BAM 7.6: created keys](screenshots/BAM_7.6.jpg)

**7.7:** Ran runbook Steps 0-3 (tools, caller identity, `bash -n` passed) on 13 Dec 2026. Did not run the script for this task.

📸 Screenshot: [BAM 7.7: runbook Steps 0-3](screenshots/BAM_7.7.jpg)
