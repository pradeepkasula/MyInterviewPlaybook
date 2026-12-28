---
track: hibernate
slug: performance
title: Caching and Performance
mono: Perf
prefix: HP
order: 2
summary: First- and second-level cache, query cache, batching, fetch plans and reading Hibernate's SQL in production.
---
## Intermediate

### Q: How do you see the SQL Hibernate runs, with bind values and timings, without hurting production? {coding}
**During development:**

```properties
# the SQL statements
logging.level.org.hibernate.SQL=DEBUG
# bind parameter values (Hibernate 6)
logging.level.org.hibernate.orm.jdbc.bind=TRACE
# statistics: query counts and times per session
spring.jpa.properties.hibernate.generate_statistics=true
logging.level.org.hibernate.stat=DEBUG
# warn about queries slower than 200 ms (Hibernate 6.2+)
spring.jpa.properties.hibernate.log_slow_query=200
```

Avoid `spring.jpa.show-sql=true`: it prints to standard output, bypasses the logging framework and shows no bind values.

**In tests:** assert the number of queries so N+1 regressions fail the build, for example with a datasource proxy library (datasource-proxy or p6spy) and a counting listener, or Hibernate `Statistics.getPrepareStatementCount()`.

**In production:** keep SQL logging off, since it is slow and can log personal data in bind values. Use instead: slow query logging in the database (`log_min_duration_statement` in PostgreSQL), `pg_stat_statements` for the heaviest queries, Hibernate's slow query log, and tracing (Micrometer with a JDBC observation) so a slow request shows which statements it ran.


## Experienced

### Q: How do Hibernate's first-level and second-level caches differ, and when is the query cache harmful? {theory}
- **First-level cache:** the persistence context itself. It is always on, scoped to one `EntityManager` (usually one transaction), and guarantees that one row maps to one object in that unit of work. It is not shared between requests.
- **Second-level cache (L2):** optional, shared across sessions in the same JVM or cluster (Ehcache, Infinispan, Hazelcast through JCache). It stores entity state by ID and must be enabled per entity with `@Cache(usage = READ_WRITE)` or similar. Best for read-mostly reference data: product types, rate tables, country lists.
- **Query cache:** stores the list of IDs a query returned for given parameters, and then loads the entities (from L2 if cached).

When the query cache hurts:
- Any insert, update or delete to a table **invalidates every cached query** that touches that table, so on frequently written tables you pay the bookkeeping and almost never get a hit.
- If the entities are not also in L2, each hit triggers one load per ID: an N+1 made by the cache.
- High-cardinality parameters fill memory with entries that are used once.

Other cautions: L2 changes made outside Hibernate (another service, a batch SQL job) are invisible, so data goes stale; and in a cluster you need a distributed or invalidating cache. Many teams prefer an explicit application cache (Spring Cache with Redis) for DTOs, which is easier to reason about.

### Q: A JPQL bulk update runs fine, but afterwards the application still shows the old values. Why? {scenario}
Bulk statements such as `update Policy p set p.status = 'LAPSED' where p.dueDate < :d` go straight to the database. They **bypass the persistence context**: entities already loaded in the current `EntityManager` keep their old state, and later reads of those IDs in the same transaction return the cached objects, not the database rows. The second-level cache can also keep stale copies (Hibernate invalidates affected cache regions for HQL bulk updates, but not for native SQL unless told which entities it touches).

Worse, if the stale entity is changed and flushed later, it can overwrite the bulk update with old values.

Fixes:
- Run bulk operations in their own transaction, before loading the entities, or clear the context afterwards. With Spring Data: `@Modifying(clearAutomatically = true, flushAutomatically = true)`.

```java
@Modifying(clearAutomatically = true, flushAutomatically = true)
@Query("update Policy p set p.status = :s where p.dueDate < :d")
int lapseOverdue(@Param("s") PolicyStatus s, @Param("d") LocalDate d);
```

- Use `@Version` on entities so a stale write fails instead of silently overwriting. Note that bulk updates do not increment the version unless you write `update versioned Policy ...` or set it yourself.
- For native bulk SQL, tell Hibernate which entities are affected (`NativeQuery.addSynchronizedEntityClass`) so cache regions are invalidated.
