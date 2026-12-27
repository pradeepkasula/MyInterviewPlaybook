---
track: java
slug: jvm
title: JVM, Memory and Performance
mono: JVM
prefix: JV
order: 4
summary: Memory areas, garbage collectors, thread dumps, heap dumps and diagnosing CPU, latency and memory problems in production.
---
## Experienced

### Q: A Java service suddenly uses 100% CPU and requests hang. How do you find the cause? {scenario}
Find which threads burn CPU, then what code they run.

1. **Find the hot threads:** `top -H -p <pid>` lists threads by CPU. Convert the busy thread IDs to hex (`printf '%x' 12345`).
2. **Take thread dumps:** `jcmd <pid> Thread.print` (or `jstack`) three times, a few seconds apart. Match the hex IDs to the `nid=0x...` field and read the stack. A thread that is RUNNABLE in the same frames in every dump is your hot loop.
3. **Check whether it is the GC:** if the busy threads are `GC Thread` or `G1 Conc`, the heap is nearly full and the JVM is collecting back to back. Check `jstat -gcutil <pid> 1000` and the GC log, then treat it as a memory problem.
4. **Common causes found this way:** an infinite loop on a bad input, a catastrophic regular expression (backtracking on a crafted string), a busy retry loop without backoff, `HashMap` corrupted by concurrent writes (in old JDKs this could loop forever), or heavy JSON or logging in a hot path.

For hanging requests without high CPU, the same dumps show threads BLOCKED on a lock or WAITING on a pool (database connections, HTTP client), which points to deadlocks or pool exhaustion. Continuous profiling (async-profiler or Java Flight Recorder: `jcmd <pid> JFR.start duration=60s filename=cpu.jfr`) gives a flame graph with far less guesswork. Fix the code, add a timeout or input limit, and add an alert on CPU and thread pool saturation.

### Q: After traffic grows, a service shows GC pauses of 1 to 2 seconds. How do you diagnose and tune it? {scenario}
Start with data, not flags.

**Turn on GC logging** (cheap, keep it in production): `-Xlog:gc*:file=/logs/gc.log:time,uptime:filecount=5,filesize=20m`. Look at pause times, the cause of each pause, heap after GC, and the allocation rate.

**Read the pattern:**

- Heap after GC keeps rising: a leak or a cache that is too large. Take a heap dump and fix the code; tuning will not help.
- Heap after GC is stable but high: the live data set does not fit comfortably. Give the heap more room (in containers, `-XX:MaxRAMPercentage=75`) or reduce what you keep in memory.
- Many short-lived objects and frequent young pauses: the allocation rate is high. Profile allocations with JFR and cut the waste (large intermediate collections, string building in loops, loading whole result sets).
- Full GC events: G1 fell back to a stop-the-world collection (humongous objects from big arrays, or the heap filled faster than concurrent marking).
**Pick the collector for the goal:** G1 (default) with `-XX:MaxGCPauseMillis=200` is fine for most services. For strict latency on large heaps, use ZGC (`-XX:+UseZGC`, generational by default since JDK 23), which keeps pauses under a millisecond at some CPU cost.
**Change one thing at a time** and compare p99 latency and throughput under the same load test.
