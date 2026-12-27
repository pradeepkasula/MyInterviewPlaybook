---
track: aws
slug: networking
title: Networking
mono: VPC
prefix: AN
order: 2
summary: VPCs, subnets, route tables, security groups, NAT, load balancers and troubleshooting connectivity.
---
## Beginner

### Q: What is the difference between a security group and a network ACL? {theory}
| | Security group | Network ACL |
|---|---|---|
| Attached to | an elastic network interface (an instance, task, RDS, Lambda in a VPC) | a subnet |
| State | stateful: return traffic is allowed automatically | stateless: you must allow return traffic (ephemeral ports 1024 to 65535) explicitly |
| Rules | allow rules only | allow and deny rules, evaluated in number order |
| Sources | CIDRs or other security groups | CIDRs only |

In practice, security groups do almost all the work. Reference groups instead of IP ranges: the database group allows port 5432 only from the application's security group, so it keeps working as tasks come and go. Use network ACLs as a coarse extra layer, for example to deny a known bad CIDR for a whole subnet.

## Experienced

### Q: Services in a new private subnet cannot call an external partner API, but the same code works elsewhere. How do you troubleshoot? {scenario}
Walk the path a packet takes, from the task outward.

1. **DNS:** can the task resolve the host? The VPC needs `enableDnsSupport` and `enableDnsHostnames`; a custom DHCP option set or a private hosted zone can shadow the name.
2. **Security group egress:** the default allows all outbound, but hardened groups often allow only specific ports. Check that 443 to the destination is allowed.
3. **Route table of the subnet:** a private subnet needs `0.0.0.0/0` pointing to a NAT gateway. A new subnet often gets the VPC's main route table, which has only the local route, so traffic has nowhere to go.
4. **The NAT gateway itself:** it must sit in a **public** subnet whose route table sends `0.0.0.0/0` to an internet gateway, and it needs an Elastic IP.
5. **Network ACLs:** both on the private subnet and the NAT's subnet; they are stateless, so ephemeral return ports must be allowed.
6. **The partner side:** many partners allowlist source IPs. Traffic now leaves from the new NAT gateway's Elastic IP, which they may not know.

Tools: VPC Reachability Analyzer traces the path and names the blocking component; VPC Flow Logs show `REJECT` records; from inside the container, `curl -v` and `nslookup` separate DNS, TCP and TLS failures. For AWS services (S3, DynamoDB, Secrets Manager), use VPC endpoints instead of sending that traffic through NAT, which is cheaper and keeps it private.
