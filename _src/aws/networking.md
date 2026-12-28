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

### Q: After a deploy behind an Application Load Balancer, users get intermittent 502 errors. How do you diagnose and fix it? {scenario}
A 502 from the ALB means it received an invalid response or a closed connection from the target. Check ALB access logs and the `HTTPCode_ELB_502_Count` and `HTTPCode_Target_5XX_Count` metrics to separate ALB-generated errors from errors your app returned.

Common causes:
- **Keep-alive timeout mismatch:** the ALB reuses connections for up to its idle timeout (60 seconds by default). If the application's server closes idle connections sooner (some servers default to 5 to 20 seconds), the ALB sometimes sends a request on a connection the target just closed. Fix: set the app server's keep-alive timeout longer than the ALB idle timeout, for example `server.tomcat.keep-alive-timeout=75s` in Spring Boot.
- **Tasks stopped mid-request during deployment:** the target is killed before the ALB stops sending to it. Fix: enable graceful shutdown (`server.shutdown=graceful`), set the target group deregistration delay longer than your longest request, and give the container a stop timeout to match.
- **New tasks receiving traffic before they are ready:** health checks that pass before the application context and pools are up. Point the health check at the readiness endpoint and add a slow start or a grace period.
- **The app crashing or closing connections under load:** look for OOM kills and thread pool exhaustion in the task logs.

Fix, then confirm with a deploy under load while watching the 502 count stay at zero.
