---
track: hibernate
slug: performance
title: Caching and Performance
mono: Perf
prefix: HP
order: 2
summary: First- and second-level cache, query cache, batching, fetch plans and reading Hibernate's SQL in production.
---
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
