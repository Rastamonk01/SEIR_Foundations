#!/usr/bin/env python3
"""BAM_7.1 — check your VPC plan before you build it.
Edit VPC_CIDR and SUBNETS to match YOUR network_architecture file, then run:
    python3 check_my_vpc.py
Names must start with "public" or "private" so the script can count tiers.
"""
import ipaddress

VPC_CIDR = "10.182.0.0/16"           # <-- replace with YOUR VPC CIDR
SUBNETS = {                          # <-- replace with YOUR subnets (name: CIDR)
    "public-a":   "10.182.1.0/24",
    "public-b":   "10.182.2.0/24",
    "public-c":   "10.182.3.0/24",
    "private1-a": "10.182.11.0/24",
    "private1-b": "10.182.12.0/24",
    "private1-c": "10.182.13.0/24",
    "private2-a": "10.182.21.0/24",
    "private2-b": "10.182.22.0/24",
    "private2-c": "10.182.23.0/24",
}

RFC1918 = [ipaddress.ip_network(n) for n in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")]
problems = []

vpc = ipaddress.ip_network(VPC_CIDR)          # raises an error if host bits are set
if not any(vpc.subnet_of(block) for block in RFC1918):
    problems.append(f"VPC {vpc} is not inside an RFC 1918 block")
if not 16 <= vpc.prefixlen <= 28:
    problems.append(f"VPC prefix /{vpc.prefixlen} is outside AWS's /16-/28 limit")

nets = {}
print(f"{'Name':<14}{'CIDR':<18}{'Mask':<17}{'Total':>7}{'AWS usable':>12}  Usable range")
for name, cidr in SUBNETS.items():
    net = ipaddress.ip_network(cidr)
    nets[name] = net
    total = net.num_addresses
    usable = total - 5                         # AWS reserves 5 per subnet
    first, last = net[4], net[-2]              # .0-.3 and the last address are reserved
    print(f"{name:<14}{str(net):<18}{str(net.netmask):<17}{total:>7}{usable:>12}  {first} - {last}")
    if not net.subnet_of(vpc):
        problems.append(f"{name} {net} is NOT inside the VPC {vpc}")
    if not 16 <= net.prefixlen <= 28:
        problems.append(f"{name} prefix /{net.prefixlen} is outside AWS's /16-/28 limit")

names = list(nets)
for i, a in enumerate(names):
    for b in names[i + 1:]:
        if nets[a].overlaps(nets[b]):
            problems.append(f"{a} {nets[a]} OVERLAPS {b} {nets[b]}")

public = sum(n.lower().startswith("public") for n in names)
private = sum(n.lower().startswith("private") for n in names)
if public < 3:
    problems.append(f"only {public} public subnets (need at least 3)")
if private < 6:
    problems.append(f"only {private} private subnets (need at least 6)")

print(f"\nPublic: {public}  Private: {private}  Total AWS-usable: {sum(n.num_addresses - 5 for n in nets.values()):,}")
if problems:
    print("\nPLAN FAILED:")
    for p in problems:
        print("  -", p)
    raise SystemExit(1)
print("\nPLAN OK — Chewbacca approves. RRRRAAAWWWRRR!")
