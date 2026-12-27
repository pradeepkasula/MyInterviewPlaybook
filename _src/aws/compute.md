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
