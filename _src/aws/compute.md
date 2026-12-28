---
track: aws
slug: compute
title: Compute and Containers
mono: EC2
prefix: AC
order: 1
summary: EC2, ECS, Fargate, EKS and Lambda for Java services, scaling and choosing the right compute.
---
## Intermediate

### Q: When would you run a Spring Boot service on ECS Fargate, EKS or Lambda? {design}
| | ECS on Fargate | EKS | Lambda |
|---|---|---|---|
| You manage | task definitions and services | Kubernetes cluster add-ons, upgrades, manifests | functions and triggers |
| Fits | steady HTTP services, workers | many teams, portability, the Kubernetes ecosystem (operators, service mesh) | spiky or event-driven work, glue code, low traffic |
| Java concerns | none special | none special | cold starts, 15-minute limit, one request per instance |
| Cost shape | per vCPU and GB per second while running | cluster fee plus nodes or Fargate | per request and GB-second, zero when idle |

How to choose:
- **Default for a typical Spring Boot microservice:** ECS on Fargate. No servers or cluster to patch, simple autoscaling, and it works well with ALB, IAM task roles and CloudWatch.
- **EKS** when the organization already runs Kubernetes, needs the same platform on-premises or across clouds, or depends on Kubernetes tooling. It needs a platform team.
- **Lambda** for event handlers (S3 uploads, SQS, EventBridge schedules) and APIs with very uneven traffic. For Java, reduce cold starts with SnapStart, a lean framework or no framework, and avoid opening a new database connection per invocation.

Mention the trade-off out loud: the less you manage, the less you can tune.

### Q: How does autoscaling decide when to add instances, and which metric should you scale a Java API on? {design}
ECS services, EC2 Auto Scaling groups and EKS (through the Horizontal Pod Autoscaler or KEDA) mostly use **target tracking**: you pick a metric and a target value, and AWS adds or removes capacity to keep the metric near it. Step and scheduled scaling cover special cases (known daily peaks, a planned campaign).

Choosing the metric for a Java service:
- **CPU utilization** (for example target 60 percent) works when the service is CPU-bound. Keep the target well below 100 so there is headroom while new tasks start.
- **Requests per target** (`ALBRequestCountPerTarget`) fits I/O-bound APIs where CPU stays low while latency climbs.
- **Queue depth or backlog per worker** for consumers (SQS `ApproximateNumberOfMessagesVisible` divided by tasks).
- **Memory** is usually a poor scaling signal for the JVM, because the heap grows and stays allocated regardless of load.

Design points interviewers look for:
- Scale-out must be faster than the load rises: JVM start and warm-up take time, so keep a minimum task count, use scheduled scaling before known peaks, and speed up startup.
- Scale in slowly (cool-down) to avoid flapping.
- Downstream limits cap useful scaling: more tasks also means more database connections, so check the pool size times the maximum task count against the database limit.
- Load test to find the requests per task at your latency target, then set the target from that number.
