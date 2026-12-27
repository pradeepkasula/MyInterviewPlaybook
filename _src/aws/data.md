---
track: aws
slug: data
title: Databases and Storage
mono: RDS
prefix: AD
order: 4
summary: RDS and Aurora, DynamoDB, S3, connection management, backups and data cost and performance.
---
## Experienced

### Q: During a traffic spike, a Lambda function that writes to RDS PostgreSQL exhausts the database's connections. How do you fix it? {scenario}
Each concurrent Lambda execution environment opens its own connection (or pool). A spike to 800 concurrent executions means up to 800 connections, PostgreSQL hits `max_connections`, and both the Lambda and every other application using that database start failing.

Fixes, usually combined:
- **RDS Proxy** between Lambda and the database. It pools and multiplexes connections, so thousands of short Lambda calls share a small number of database connections, and it handles failover more smoothly. Connect with IAM authentication and keep transactions short (session state such as prepared statements can pin a connection).
- **Limit concurrency:** set reserved concurrency on the function so it cannot exceed what the database can take.
- **Buffer writes:** put an SQS queue in front and let a consumer write in batches with controlled concurrency, which also smooths spikes.
- **Reuse connections correctly:** create the client outside the handler so warm invocations reuse it, and use a pool size of 1 per execution environment.
- **Right-size the database** and watch `DatabaseConnections`, CPU and `max_connections` in CloudWatch with alerts.

If the workload is mostly key lookups at high scale, DynamoDB avoids connection limits entirely; mention that as a design alternative, not a quick fix.
