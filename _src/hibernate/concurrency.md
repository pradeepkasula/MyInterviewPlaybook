---
track: hibernate
slug: concurrency
title: Locking and Concurrency
mono: Lock
prefix: HC
order: 3
summary: Optimistic and pessimistic locking, version columns, lost updates and handling conflicts well.
---
## Experienced

### Q: Two underwriters edit the same policy and one sometimes gets OptimisticLockException. How do you handle it so users do not lose work? {scenario}
The exception is the system working correctly: with a `@Version` column, Hibernate adds `where version = ?` to the update, sees zero rows changed and refuses to overwrite the other person's edit. The goal is to handle it well, not to remove it.

1. **Carry the version through the UI.** Send the version to the client with the form and back with the update, and compare it with the stored one. If you re-load the entity in a new transaction and copy fields onto it, the check only covers the milliseconds of that transaction and lost updates can still happen.
2. **Return a clear conflict.** Map `OptimisticLockException` and `ObjectOptimisticLockingFailureException` to HTTP 409 with the current state, so the UI can show what changed and let the user merge or retry.
3. **Retry automatically only when safe:** for system updates that recompute from current data (counters, status from events), a short retry with Spring Retry is fine. Never silently retry a human's edit.
4. **Reduce conflicts:** split rarely related fields into separate entities, or use pessimistic locking (`@Lock(PESSIMISTIC_WRITE)` with a lock timeout) for short, highly contended operations such as allocating the next number.

The version check in the service, with the version sent back by the client:

```java
@Transactional
public PolicyDto update(long id, UpdatePolicyRequest req) {
    Policy p = repo.findById(id).orElseThrow();
    if (p.getVersion() != req.version()) throw new StaleEditException(p.getVersion());
    p.apply(req);
    return PolicyDto.from(p);
}
```
