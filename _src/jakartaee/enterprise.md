---
track: jakartaee
slug: enterprise
title: Transactions, CDI and Messaging
mono: JTA
prefix: EE
order: 3
summary: CDI, EJB, JTA container-managed transactions, JMS messaging and how they compare with Spring.
---
## Experienced

### Q: How do container-managed transactions work with EJB, CDI and JTA, and how do they compare with Spring's @Transactional? {theory}
In Jakarta EE, the container wraps each business method and starts, joins or suspends a JTA transaction based on an attribute:

- **EJB:** `@TransactionAttribute(REQUIRED)` is the default on every session bean method; others are `REQUIRES_NEW`, `MANDATORY`, `SUPPORTS`, `NOT_SUPPORTED` and `NEVER`.
- **CDI beans:** `@jakarta.transaction.Transactional(TxType.REQUIRED)` gives the same behaviour through an interceptor.

JTA's transaction manager can coordinate several resources (two databases, a database and a JMS queue) with two-phase commit (XA).

Rollback rules differ, which is a classic trap:
- EJB rolls back on system exceptions (`RuntimeException`) and not on checked application exceptions unless marked `@ApplicationException(rollback = true)`.
- `@jakarta.transaction.Transactional` and Spring's `@Transactional` both roll back on unchecked exceptions by default and commit on checked ones, unless you set `rollbackOn` or `rollbackFor`.

Comparison with Spring: Spring's `@Transactional` uses the same propagation ideas through a `PlatformTransactionManager`, usually a local `JpaTransactionManager` rather than JTA, so no XA by default. Both are proxy or interceptor based, so self-invocation inside the same bean bypasses the transaction in both worlds. Modern designs usually avoid XA and use local transactions with the outbox pattern.

### Q: A JMS listener keeps receiving the same bad message, fails, and blocks everything behind it in the queue. How do you fix it? {scenario}
This is a poison message: processing throws, the transaction rolls back, the broker redelivers, and it fails again forever.

Immediate fix:
- Move the message off the main queue (the broker console, or a temporary consumer) so the backlog can drain, and keep it for analysis.

Permanent fix:
- **Set a redelivery limit with a dead letter queue.** In ActiveMQ Artemis use `max-delivery-attempts` and `dead-letter-address`; in IBM MQ use the backout threshold and backout queue; WebLogic uses a redelivery limit and an error destination.
- **Add backoff** between redeliveries (`redelivery-delay`) so transient failures (a database blip) get time to recover.
- **Separate failure types in code:** a validation or parsing error will never succeed, so reject it straight to the DLQ (or record it and commit); a transient error should be retried.
- **Read the redelivery count** (`JMSXDeliveryCount`) to log and alert before the limit.
- **Make processing idempotent,** because redelivery after a partial success is normal.
- **Monitor the DLQ** with an alert and a replay tool, so dead messages get handled rather than forgotten.
