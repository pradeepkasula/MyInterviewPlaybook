---
track: java
slug: collections
title: Collections
mono: Coll
prefix: JL
order: 2
summary: HashMap internals, List, Set and Map choices, ordering, concurrent collections and complexity trade-offs.
---
## Intermediate

### Q: How does HashMap work internally in Java 8 and later? {theory}
A `HashMap` is an array of buckets (default capacity 16, load factor 0.75).

1. **Hashing:** `hash = key.hashCode() ^ (h >>> 16)` spreads the high bits, and the bucket index is `hash & (capacity - 1)` (capacity is always a power of two).
2. **Collisions:** entries in the same bucket form a linked list. Since Java 8, when one bucket holds more than 8 entries and the table has at least 64 buckets, the list becomes a red-black tree (treeification), so worst-case lookup is O(log n) instead of O(n). It turns back into a list below 6.
3. **Lookup:** find the bucket, then compare hash and `equals()` to find the key.
4. **Resize:** when size exceeds capacity times load factor, the table doubles and entries are split between the old index and old index plus old capacity. Resizing is O(n), so pre-size with `new HashMap<>(expected * 4 / 3 + 1)` when you know the size.

Things to mention: one `null` key is allowed (bucket 0), iteration order is not guaranteed (use `LinkedHashMap` for insertion order, `TreeMap` for sorted keys), and `HashMap` is not thread-safe: concurrent writes can lose entries, so use `ConcurrentHashMap`.
