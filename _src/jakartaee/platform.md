---
track: jakartaee
slug: platform
title: Platform and Migration
mono: EE
prefix: EP
order: 1
summary: J2EE to Java EE to Jakarta EE, application servers versus embedded runtimes, and moving legacy enterprise apps forward.
---
## Beginner

### Q: What is the difference between J2EE, Java EE and Jakarta EE, and why did the javax to jakarta rename matter? {theory}
They are the same family of enterprise Java specifications under three names:

| Name | Years | Owner | Notes |
|---|---|---|---|
| J2EE | 1999 to 2006 | Sun | EJB 2, heavy XML deployment descriptors |
| Java EE 5 to 8 | 2006 to 2017 | Sun, then Oracle | annotations, EJB 3, JPA, CDI, JAX-RS |
| Jakarta EE 8 onward | 2019 onward | Eclipse Foundation | Jakarta EE 8 kept `javax.*`; Jakarta EE 9 renamed every package to `jakarta.*` |

The rename matters because Oracle kept the `javax` trademark, so all new versions live under `jakarta.*`. Code and libraries compiled against `javax.servlet`, `javax.persistence` or `javax.validation` do not work on a Jakarta EE 9+ runtime (Tomcat 10, Hibernate 6, Spring Framework 6, Spring Boot 3). Migrating means changing imports, upgrading every library to a Jakarta-compatible version, and checking transitive dependencies; tools such as OpenRewrite automate most of it.

A specification is only an API plus rules. Implementations include WildFly, Payara, Open Liberty and TomEE (full servers), and individual pieces such as Hibernate (Persistence), Tomcat (Servlet) and Weld (CDI), which Spring uses too.

## Experienced

### Q: A large EAR application runs on WebLogic and must move to containers on the cloud. How do you plan the migration? {scenario}
Treat it as a staged modernization with the app working at every step.

1. **Inventory what the server provides:** JNDI data sources, JMS queues, JTA/XA transactions, EJB remoting, server-specific APIs (WebLogic startup classes, work managers), clustering and HTTP session replication, security realms, and scheduled timers.
2. **Pick the target runtime:** a lighter Jakarta EE runtime in a container (Open Liberty or WildFly) needs fewer code changes; Spring Boot needs more rewriting but fits the rest of a Spring estate. Many teams lift to a container-friendly EE runtime first and refactor later.
3. **Remove what containers fight:** replace session replication with stateless services or an external session store (Redis), XA with the outbox pattern or idempotent consumers, server timers with a scheduler that runs on one instance, and file-system state with object storage.
4. **Externalize configuration and secrets** (environment variables, a secrets manager) and make the build produce one image for every environment.
5. **Split the EAR gradually** using the strangler pattern: route one module's URLs to a new service behind the gateway while the rest still runs in the old app.
6. **Prove it:** run both side by side, compare responses and performance under production-like load, and keep a rollback path until the new path is stable.

Call out the risks interviewers want to hear: hidden XA dependencies, EJB remote clients in other systems, and licensing or support dates driving the timeline.

### Q: An application on an app server fails with ClassCastException: "com.acme.Policy cannot be cast to com.acme.Policy". Why, and how do you fix it? {scenario}
The two classes have the same name but were loaded by **different class loaders**, and to the JVM a class is identified by its name plus its loader. This happens with the layered class loaders of application servers.

Common causes:
- The same JAR is inside the EAR's `lib/`, inside a WAR's `WEB-INF/lib`, and possibly in the server's shared libraries, so different modules load their own copy.
- Parent-last ("child-first") class loading in a WAR while an EJB module uses parent-first.
- Hot redeploy: an object created by the old deployment is still cached (in a static field, a session or a cache) and the new deployment reads it.
- Objects passed between applications on the same server through JNDI or a shared cache.

How to diagnose: log `obj.getClass().getClassLoader()` and `Policy.class.getClassLoader()` at the failing line, and check where each copy came from (`-verbose:class` shows the source JAR of every loaded class).

Fixes: keep one copy of shared libraries in the EAR's `lib/` and remove duplicates from WARs; align class-loading policies; mark provided dependencies (APIs the server supplies) as `provided` in Maven; clear caches or restart instead of hot redeploy; and pass data between applications as serialized DTOs or JSON, not live objects.

### Q: After a crash, XA transactions between the database and the JMS broker stay in doubt and some rows stay locked. How do you resolve this and avoid it? {scenario}
With two-phase commit, the transaction manager tells both resources to prepare, then to commit. If the coordinator crashes after prepare and before commit, each resource holds a prepared, in-doubt transaction and keeps its locks until it learns the outcome.

Resolve:
- Restart the application server with its **transaction log intact**; its recovery manager reads the log and commits or rolls back the in-doubt branches. Losing the log (an ephemeral container disk) is the usual reason recovery never happens.
- If recovery cannot run, a DBA resolves them by hand, guided by the log: in PostgreSQL, list them with `select * from pg_prepared_xacts` and finish with `COMMIT PREPARED 'gid'` or `ROLLBACK PREPARED 'gid'`; brokers have similar admin commands.
- Make sure the database user used by recovery has permission to see and finish prepared transactions.

Avoid it:
- Keep transaction logs on persistent storage and test recovery as part of failover drills.
- Better, drop XA: write the business change and an outbox row in one local database transaction, and have a relay publish the outbox to the broker; make consumers idempotent. You get reliable delivery without a distributed transaction coordinator.
