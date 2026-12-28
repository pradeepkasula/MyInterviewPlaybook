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

### Q: How do you store and rotate secrets for a Spring Boot service on AWS? Secrets Manager or Parameter Store? {theory}
| | Secrets Manager | SSM Parameter Store (SecureString) |
|---|---|---|
| Built-in rotation | yes, with managed rotation for RDS, Aurora, Redshift and DocumentDB, or a custom Lambda | no (build it yourself) |
| Cost | per secret per month plus API calls | standard parameters free; advanced parameters cost |
| Size | up to 64 KB | 4 KB standard, 8 KB advanced |
| Cross-account and replication | yes, with resource policies and multi-region replicas | limited |

Rule of thumb: Secrets Manager for credentials that must rotate (database passwords, API keys), Parameter Store for configuration and secrets that rarely change.

Getting them into the app:
- **ECS:** reference the secret in the task definition (`secrets` with `valueFrom`) so ECS injects it as an environment variable at start; the task execution role needs `secretsmanager:GetSecretValue`.
- **Spring Cloud AWS:** `spring.config.import=aws-secretsmanager:/prod/policy-service/db` loads secrets as properties.
- **EKS:** the Secrets Store CSI driver with the AWS provider, or External Secrets Operator.

Rotation without outages: injected environment variables only change on restart, so either roll the tasks after rotation, or use the alternating-users rotation strategy (two database users, one active while the other is rotated), or the AWS JDBC driver or secrets caching client that re-reads the secret on authentication failure. Encrypt with a customer-managed KMS key when you need key policies and audit, and never log or bake secrets into images.
