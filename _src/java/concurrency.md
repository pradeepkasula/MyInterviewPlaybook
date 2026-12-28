---
track: java
slug: concurrency
title: Concurrency
mono: Thr
prefix: JT
order: 3
summary: Java Memory Model, locks, atomics, executors, CompletableFuture, virtual threads and concurrency bugs in production.
---
## Experienced

### Q: What does happens-before mean in the Java Memory Model, and when is volatile enough? {theory}
Without synchronization, one thread may never see another thread's write, or see writes in a different order, because of CPU caches and compiler or CPU reordering. The Java Memory Model defines **happens-before** rules: if action A happens-before B, then B sees A's effects and everything A saw.

Main happens-before edges:
- unlocking a monitor happens-before every later lock of the same monitor;
- a write to a `volatile` field happens-before every later read of it;
- `Thread.start()` happens-before the started thread's actions, and a thread's actions happen-before another thread's `join()` returns;
- completing a task in an executor or `CompletableFuture` happens-before code that observes its result.

**When `volatile` is enough:** one writer and many readers of a value that does not depend on its previous value, such as a `stop` flag or publishing a fully built immutable object.

```java
private volatile boolean running = true;
void stop() { running = false; }          // other thread sees it promptly
void loop() { while (running) work(); }
```

**When it is not:** read-modify-write operations. `count++` on a volatile is still a race. Use `AtomicLong` or `LongAdder` (high contention), or a lock when several fields must change together. Also mention safe publication: final fields of a properly constructed object are visible to all threads without extra synchronization.

### Q: Two threads deadlock in production roughly once a week. How do you find and fix it? {scenario}
**Find it:** when the symptom appears (requests hang, a thread pool stops making progress), take a thread dump with `jcmd <pid> Thread.print`. The JVM detects monitor and `ReentrantLock` deadlocks itself and prints a "Found one Java-level deadlock" section showing which thread holds which lock and waits for which. Automate this: a scheduled check with `ThreadMXBean.findDeadlockedThreads()` that logs dumps and raises an alert, so the evidence is captured before someone restarts the service.

**Typical causes:**
- Two code paths taking the same two locks in opposite order (transfer from A to B locks A then B, transfer from B to A locks B then A).
- Calling out to unknown code (a listener, a callback, a logging appender) while holding a lock.
- Database-level deadlocks that look similar from Java: two transactions update the same rows in different orders; PostgreSQL detects these and aborts one with an error.

**Fix:**
- Impose a global lock order (for example always lock the account with the lower ID first).
- Hold locks for as short a time as possible and never call external code inside them.
- Use `tryLock(timeout)` so a thread backs off instead of waiting forever.
- Prefer higher-level tools that avoid explicit locks: `ConcurrentHashMap.compute`, atomic variables, or confining state to one thread or actor.

Reproduce it with a stress test that runs the two paths concurrently, so the fix is proven rather than hoped for.
