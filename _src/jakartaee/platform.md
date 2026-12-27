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
