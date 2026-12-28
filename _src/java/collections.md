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

### Q: ArrayList, LinkedList or ArrayDeque: which do you choose, and why? {theory}
| Operation | ArrayList | LinkedList | ArrayDeque |
|---|---|---|---|
| get(i) | O(1) | O(n) | not supported |
| add at end | amortized O(1) | O(1) | amortized O(1) |
| add or remove at front | O(n) | O(1) | O(1) |
| insert in the middle (by index) | O(n) shift | O(n) to find the spot | not supported |
| memory | compact array | a node object (about 24 extra bytes) per element | compact circular array |

In practice:
- **`ArrayList`** is the default list. Contiguous memory makes iteration fast thanks to CPU caches, which usually beats `LinkedList` even for inserts in the middle.
- **`ArrayDeque`** is the right stack or queue (`push`, `pop`, `offer`, `poll`); it is faster than both `Stack` (synchronized, legacy) and `LinkedList`.
- **`LinkedList`** is rarely the best choice. Its O(1) insert only applies when you already hold an iterator at the position.

Also mention: neither `ArrayList` nor `ArrayDeque` is thread-safe; `ArrayDeque` does not accept `null`; and pre-size an `ArrayList` (`new ArrayList<>(n)`) when you know the size, to avoid repeated copying.

## Experienced

### Q: A ConcurrentModificationException appears in production in code that removes items while looping. Why, and how do you fix it? {scenario}
Most `java.util` collections keep a modification count. Their iterators are *fail-fast*: if the collection changes structurally while you iterate, other than through the iterator itself, the next `next()` throws `ConcurrentModificationException`.

Two different causes produce it:

**1. Same thread, removing inside a for-each loop:**

```java
for (Claim c : claims) {
    if (c.isClosed()) claims.remove(c);   // throws on the next iteration
}
```

Fix with `claims.removeIf(Claim::isClosed);`, an explicit `Iterator` and `it.remove()`, or by building a new filtered list with a stream.

**2. Another thread changes the collection** while this one iterates, for example a shared `ArrayList` or `HashMap` in a singleton bean. Here the exception is a lucky warning of a real data race (it is not guaranteed to be thrown). Fix the sharing: use `ConcurrentHashMap` or `CopyOnWriteArrayList` (good for rarely changed, often read lists), copy the collection under a lock before iterating, or stop sharing mutable state.

In an interview, ask which case it is first: the stack trace and whether the collection is a field of a shared bean usually tell you.
