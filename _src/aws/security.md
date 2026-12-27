---
track: aws
slug: security
title: IAM and Security
mono: IAM
prefix: AS
order: 3
summary: IAM roles and policies, credentials for workloads, secrets, encryption and least privilege.
---
## Experienced

### Q: How does a container or pod get AWS credentials without storing access keys? {theory}
Workloads should assume an **IAM role** and get short-lived credentials that the SDK refreshes automatically. Long-lived access keys in environment variables or images are a classic incident source.

- **EC2:** an instance profile attaches a role; the SDK reads credentials from the instance metadata service. Require IMDSv2 so SSRF bugs cannot easily steal them.
- **ECS and Fargate:** set a **task role** in the task definition. The ECS agent serves credentials per task, so two tasks on the same host get different permissions. The separate **task execution role** is only for ECS itself (pulling images, reading secrets for injection, writing logs).
- **EKS:** EKS Pod Identity (or the older IRSA, which federates the service account's OIDC token through `AssumeRoleWithWebIdentity`) maps a Kubernetes service account to a role, so each pod gets only its service's permissions.
- **Lambda:** the execution role.

In Java, the AWS SDK v2 `DefaultCredentialsProvider` finds all of these with no code changes. Then apply least privilege: one role per service, actions and resources scoped (`s3:GetObject` on one bucket prefix, not `s3:*`), conditions where useful, and CloudTrail plus IAM Access Analyzer to find unused permissions.
