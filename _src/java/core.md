---
track: java
slug: core
title: Core Java
mono: Core
prefix: JC
order: 1
summary: Object basics, equals and hashCode, immutability, exceptions, generics and the language rules interviewers probe.
---
## Beginner

### Q: What is the contract between equals() and hashCode(), and what breaks if you violate it? {theory}
The contract: if `a.equals(b)` is true, then `a.hashCode() == b.hashCode()` must be true. The reverse is not required (different objects may share a hash code). Both must be consistent over time while the fields used do not change.

What breaks when you override `equals` but not `hashCode`: hash-based collections look in the wrong bucket, so `set.contains(x)` returns false for an equal object, a `HashMap` gets duplicate keys, and lookups silently miss.

```java
public final class PolicyNumber {
    private final String prefix;
    private final long number;

    @Override public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof PolicyNumber p)) return false;
        return number == p.number && prefix.equals(p.prefix);
    }
    @Override public int hashCode() { return Objects.hash(prefix, number); }
}
```

Two more traps: never use mutable fields in `hashCode` for objects stored as keys (changing the field "loses" the entry), and for JPA entities base equality on a business key or the ID with care, since the ID is null before persist. A Java `record` generates a correct pair for you.
