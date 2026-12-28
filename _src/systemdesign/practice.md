---
track: systemdesign
slug: practice
title: Design and Incident Practice
mono: SD
prefix: DP
order: 1
summary: New design prompts and production incident scenarios, added daily, with model answers. Builds on the System Design guide.
---
## Beginner

### Q: What is the difference between latency and throughput, and can improving one make the other worse? {theory}
- **Latency:** how long one request takes, measured as percentiles (p50, p95, p99).
- **Throughput:** how many requests the system completes per unit of time (requests per second, messages per second).

They are linked but not the same, and optimizing one can hurt the other:
- **Batching** (database writes, Kafka producer `linger.ms`, bulk API calls) raises throughput but adds waiting time to each item.
- **Running hotter:** pushing utilization toward 100% maximizes throughput but queueing makes latency grow sharply.
- **Parallel fan-out** lowers one request's latency but uses more resources per request, lowering total throughput.
- **Caching** often improves both.

In an interview, ask which one the business cares about for the feature. A checkout API needs low p99 latency; a nightly statement generator needs throughput and a deadline. Then state the target and the trade-off you are making.

### Q: What is a stateless service, and why does it make scaling easier? {theory}
A stateless service keeps no client-specific data in its own memory or disk between requests. Each request carries what is needed (a token, IDs), and shared state lives in a database, cache or object store.

Why it helps:
- **Any instance can serve any request,** so a load balancer can spread traffic freely without sticky sessions.
- **Scaling out is just adding instances,** and scaling in or replacing a crashed instance loses nothing.
- **Deployments are simpler:** rolling updates and autoscaling do not need to drain or copy state.

Where the state goes: user sessions in Redis or a signed token, uploaded files in object storage (S3), work in progress in a database or queue, and caches that are fine to lose (each instance can warm its own local cache).

Stateful parts (databases, Kafka, caches) still exist; the point is to keep them few, managed and designed for replication, while the many application instances stay disposable.


## Intermediate

### Q: Design a URL shortener: how do you generate short codes and serve redirects fast? {design}
Requirements to confirm: about 100 million new links a month, a read-to-write ratio near 100 to 1, redirects under 50 ms, optional custom aliases and expiry.

**Short code generation** (7 characters of base62 gives about 3.5 trillion codes):
- **Counter plus base62:** a unique 64-bit ID (a database sequence handed out in blocks of 1,000 per app instance, or a Snowflake-style ID) encoded in base62. No collisions and no lookups, but codes are guessable; shuffle the ID with a reversible permutation if that matters.
- **Hash of the URL** (truncated): needs a collision check and retry, and the same URL always gets the same code, which may or may not be wanted.

**Storage:** a key-value table `code -> long_url, owner, created_at, expires_at`. DynamoDB or Cassandra fit well (single-key access, easy horizontal scale); PostgreSQL is fine at moderate scale.

**Redirect path:** `GET /{code}` goes to a CDN or edge, then a cache (Redis, most reads are for a small set of hot links), then the store. Return `301` if links never change (browsers cache it, fewer hits) or `302` if you need click analytics on every visit.

**Analytics:** publish a click event to Kafka or Kinesis asynchronously, so counting never slows the redirect.

**Abuse:** rate-limit creation, scan target URLs for malware and phishing, and support takedowns.

### Q: Design a live leaderboard for a sales contest with 5 million participants and frequent score updates. {design}
Requirements to confirm: update rate (say 20,000 score changes per second at peak), reads of the top 100 and of "my rank", how fresh ranks must be, and whether there are several boards (daily, regional).

**Core data structure:** a Redis sorted set per board. `ZINCRBY board:2026-12 <points> <userId>` updates a score in O(log n); `ZREVRANGE board 0 99 WITHSCORES` gives the top 100; `ZREVRANK board <userId>` gives a user's rank. Five million members fit comfortably in memory.

**Write path:** sales events go to Kafka; a consumer validates them, applies them to the sorted set, and writes the authoritative totals to a database. The database is the source of truth; Redis can be rebuilt from it.

**Read path:** cache the top 100 for one or two seconds, since everyone reads the same thing, and serve "my rank" straight from Redis.

**Scaling further:** shard by board or region; for one enormous board, keep exact ranks for the top segment and approximate the rest with score buckets (a histogram), because nobody needs to know they are exactly 3,481,207th.

**Correctness points:** process events idempotently (event IDs) so retries do not add points twice, define tie-breaking (earlier achiever first by encoding time in the score), and push updates to clients with WebSockets or server-sent events only for the top of the board.


## Experienced

### Q: Design a notification service that sends email, SMS and push to 10 million users, respecting preferences and retrying failures. {design}
**Requirements:** many producers (claims, billing, marketing), channel preferences and quiet hours per user, templates and languages, no duplicates, priority for transactional messages over marketing, delivery tracking, and opt-out compliance.

**Flow:**
1. Producers call a Notification API or publish an event with `userId`, `type`, data and an **idempotency key**.
2. The **orchestrator** checks the idempotency key, loads user preferences and consent, chooses channels, renders the template, and applies rate limits and quiet hours.
3. It writes one message per channel to **separate queues per channel and priority** (for example `email-transactional`, `sms-marketing`), so a marketing blast cannot delay a password reset.
4. **Channel workers** call providers (SES, an SMS gateway, FCM or APNs) with timeouts and per-provider rate limits, retry transient errors with exponential backoff, fail over to a second provider for critical messages, and send permanent failures to a DLQ.
5. **Status tracking:** store each message's state, and process provider callbacks (delivered, bounced, unsubscribed) to update it and to suppress bad addresses.

**Scale:** a campaign to 10 million users is a batch job that pages through the audience and enqueues at a controlled rate; workers scale on queue depth. Store notification records in a partitioned store with a TTL.

**Trade-offs to say out loud:** at-least-once delivery plus idempotency keys instead of exactly-once; per-user ordering only where it matters; and preference and consent checks happen at send time, not only when the event is created.

### Q: A nightly batch that used to finish in 2 hours now runs past 9 AM and slows the online system. How do you fix it? {scenario}
**Stabilize first:** pause or throttle the batch during business hours (a time window and a rate limit), and make it restartable from checkpoints so stopping it does not mean starting over.

**Find where the time goes:** compare per-step timings with past runs. Typical causes:
- **Data growth with an O(n) or O(n squared) step:** a query per record (N+1), a full table scan that used to be small, or an index that was dropped.
- **Lock and resource contention:** the batch and online traffic hit the same rows or tables; long transactions hold locks and bloat the database.
- **Single-threaded processing** that never scaled with volume.
- **A slower dependency:** an external API called per record.

**Fixes:**
- Process in chunks (Spring Batch with a chunk size of 500 to 1,000 and commit per chunk), use set-based SQL or JDBC batch writes instead of row-by-row updates, and add the missing indexes.
- Partition the work by key range and run partitions in parallel, sized to what the database can take.
- Run the batch against a read replica for reads, and write results in bulk.
- Process incrementally: only records changed since the last run (a watermark or change data capture), instead of everything every night.
- Move heavy reporting to a separate analytics store.

Add a runtime alert (expected finish time) and per-step metrics so the next slowdown is caught weeks earlier.

### Q: After moving HTTP sessions to Redis, users are randomly logged out at peak hours. How do you investigate and fix it? {scenario}
Random logouts mean the app sometimes cannot find a valid session. Check these, in this order:

1. **Redis memory and eviction:** `INFO memory` and `INFO stats` show `used_memory` near `maxmemory` and growing `evicted_keys`. With an eviction policy like `allkeys-lru`, Redis deletes sessions under pressure. Fix: size Redis for peak sessions, store less in each session (IDs, not whole objects), and use `volatile-lru` or `noeviction` for a session-only instance.
2. **Timeouts and errors talking to Redis:** at peak, a small client connection pool or slow commands (`KEYS`, big values) cause timeouts, and the app treats a failed lookup as "no session". Check client metrics and the Redis slow log, raise the pool size, and treat a Redis error as a 503 rather than a logout.
3. **TTL behaviour:** confirm that each request refreshes the session expiry (sliding expiration), and that the TTL matches the configured timeout.
4. **Serialization changes:** after a deploy, classes stored in the session may fail to deserialize, which looks like a missing session. Use JSON serialization and stable DTOs.
5. **Cookies and routing:** a mismatched cookie domain or path, or two apps writing a cookie with the same name, can overwrite each other.
6. **Failover:** a replica promotion with asynchronous replication can lose recent sessions; use Redis Cluster or Sentinel with monitoring, and accept or design for that small loss.

Long term, consider stateless authentication (short-lived tokens with refresh) so a cache problem cannot log everyone out.

### Q: Design a multi-tenant SaaS platform. How do you isolate tenants' data, performance and configuration? {design}
Start with the isolation model, since it drives everything else:

| Model | Data isolation | Cost per tenant | Operations |
|---|---|---|---|
| Shared database, shared schema with a `tenant_id` column | logical, enforced in code or row-level security | lowest | one schema to migrate |
| Shared database, schema per tenant | stronger | medium | many schemas to migrate |
| Database (or account) per tenant | strongest, easy per-tenant backup and residency | highest | fleet automation required |

Many platforms mix them: shared tables for small tenants, dedicated databases for large or regulated ones (for example an insurer that requires its own data in its own region).

Key design points:
- **Tenant context everywhere:** resolve the tenant from the token at the edge, carry it through every call and event, and enforce it in the data layer (PostgreSQL row-level security, or a Hibernate filter) so one missing `where tenant_id` cannot leak data.
- **Noisy neighbours:** per-tenant rate limits and quotas, separate queues or worker pools for heavy tenants, and the option to move a large tenant to its own cell.
- **Configuration and customization:** tenant settings and feature flags in a configuration service, versioned and audited, rather than code branches per customer.
- **Cells:** group tenants into independent stacks (cells) so a bad deploy or overload affects one cell, not everyone.
- **Lifecycle:** automated onboarding, per-tenant backup and restore, data export and deletion for contract end, and per-tenant metrics for billing and support.

### Q: Search results still show records deleted an hour ago. How do you find and fix the sync problem between the database and Elasticsearch? {scenario}
The search index is a copy, and something in the copy path is failing or lagging for deletes.

Investigate:
1. **Pick one stale record** and trace it: is it deleted in the database, was a delete event produced, did the indexer receive it, and what did Elasticsearch return?
2. **Check how sync works.** Dual writes from the application ("save to DB, then call Elasticsearch") silently lose updates when the second call fails. A batch job that selects rows `updated_at > last_run` never sees hard-deleted rows at all.
3. **Look at the pipeline:** indexer error logs, a dead letter queue, consumer lag, and Elasticsearch rejections (bulk errors, mapping conflicts, version conflicts).

Fix:
- Use **change data capture** (Debezium reading the PostgreSQL WAL into Kafka) or the **outbox pattern**, so every insert, update and delete becomes an event in the same transaction as the change.
- Make the indexer idempotent and ordered per document: use the row's version as Elasticsearch's external version so an old update cannot overwrite a newer one.
- Use soft deletes or tombstone events so deletes are never invisible to the pipeline.
- Run a **reconciliation job** that compares IDs and versions between the database and the index and repairs differences, and alert on index lag and failed documents.

### Q: A partner API allows 100 requests per second but your peak is 300. How do you keep working without losing requests? {scenario}
You cannot exceed the partner's limit, so you control the rate on your side and absorb the excess.

- **Queue the work:** put calls onto a queue (SQS, Kafka) and have workers consume at a fixed rate below the limit, for example 90 per second, using a shared token bucket (Redis-based, or one consumer with a rate limiter) so the total across all instances stays under it.
- **Make the caller asynchronous:** return `202 Accepted` with a request ID and notify the user or let them poll, instead of holding an HTTP request open.
- **Prioritize:** separate queues for urgent calls (a customer waiting) and bulk work (nightly syncs), so bulk traffic uses only spare capacity.
- **Reduce calls:** cache responses that can be cached, deduplicate identical requests, and use the partner's batch endpoint if it has one.
- **Handle 429 properly:** respect `Retry-After`, back off with jitter, and retry from the queue, not in a tight loop.
- **Watch the backlog:** if peak demand is 3 times the limit for long periods, the queue grows without end; measure the drain time, alert on queue age, and negotiate a higher limit or a bulk interface with the partner.
