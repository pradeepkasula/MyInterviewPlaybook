---
track: jakartaee
slug: enterprise
title: Transactions, CDI and Messaging
mono: JTA
prefix: EE
order: 3
summary: CDI, EJB, JTA container-managed transactions, JMS messaging and how they compare with Spring.
---
## Beginner

### Q: What is CDI, and how do @Inject, scopes and qualifiers work? {theory}
CDI (Jakarta Contexts and Dependency Injection) is the standard dependency injection model in Jakarta EE, similar in spirit to Spring's container.

- **`@Inject`** asks the container for a dependency by type, on a constructor, field or setter.
- **Scopes** decide how long an instance lives: `@RequestScoped`, `@SessionScoped`, `@ApplicationScoped` (one per application) and `@Dependent` (the default, a new instance per injection point). Normal scopes are injected as client proxies, so a request-scoped bean can be injected into an application-scoped one safely.
- **Qualifiers** pick between several implementations of one type:

```java
@Qualifier @Retention(RUNTIME) @Target({TYPE, FIELD, PARAMETER, METHOD})
public @interface Sms {}

@Sms @ApplicationScoped
public class SmsNotifier implements Notifier { ... }

@ApplicationScoped
public class ClaimService {
    @Inject @Sms Notifier notifier;
}
```

- **Producers** (`@Produces`) create beans from methods, for objects the container cannot construct itself, and **interceptors** (`@AroundInvoke`) and **events** (`Event<T>` with `@Observes`) cover cross-cutting logic and decoupled notifications.

Compared with Spring: `@ApplicationScoped` is close to a Spring singleton, qualifiers play the role of `@Qualifier`, and CDI resolves injection points at deployment time, so an ambiguous or missing bean fails the deployment.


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

### Q: What are stateless, stateful and singleton session beans, and are EJBs still worth using? {theory}
- **`@Stateless`:** no conversational state. The container keeps a pool of instances and gives any of them to each call. It is the workhorse for business services, with container-managed transactions and security on every method.
- **`@Stateful`:** holds state for one client across calls (the classic shopping cart). The container may passivate it to disk and needs it to be removed (`@Remove`). It is hard to scale and rarely used in new designs.
- **`@Singleton`:** one instance per application, optionally created at startup (`@Startup`). Access is serialized by default (`@Lock(WRITE)`); use `@Lock(READ)` or `@ConcurrencyManagement(BEAN)` for concurrent reads.

Related features: `@Asynchronous` methods, `@Schedule` timers, and message-driven beans (`@MessageDriven`) for JMS.

Are they still worth it? In new Jakarta EE code, CDI beans with `@Transactional`, `@ApplicationScoped`, the Concurrency utilities and MicroProfile cover most needs with less ceremony, and EJB remoting is largely replaced by REST or messaging. EJBs remain common in legacy systems, so you should be able to read them, explain their transaction and pooling behaviour, and migrate them, usually stateless beans to CDI or Spring services first.
