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
