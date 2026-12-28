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

### Q: What is the difference between checked and unchecked exceptions, and when should you use each? {theory}
- **Checked exceptions** extend `Exception` (but not `RuntimeException`). The compiler forces callers to catch them or declare them with `throws`. Examples: `IOException`, `SQLException`.
- **Unchecked exceptions** extend `RuntimeException` (or are `Error`s). The compiler does not force handling. Examples: `IllegalArgumentException`, `NullPointerException`, `IllegalStateException`.

Guidelines:
- Use **unchecked** for programming errors and violated preconditions (a null argument, an invalid state) and for most business failures in application code; frameworks such as Spring translate data access errors into unchecked exceptions for this reason.
- Use **checked** sparingly, for recoverable conditions that the immediate caller can realistically handle, mostly in libraries.
- Never swallow an exception (`catch (Exception e) {}`); handle it, add context and rethrow, or let it propagate.
- When wrapping, keep the cause: `throw new PolicyLoadException("policy " + id, e);`.
- Do not use exceptions for normal control flow; return an `Optional` or a result type when "not found" is expected.

In lambdas and streams, checked exceptions are awkward because functional interfaces do not declare them, which is another reason modern code leans on unchecked ones.

## Experienced

### Q: How do records, sealed types and pattern matching work together in modern Java? {coding}
Together they let you model a closed set of data shapes and handle every case with compiler checks (Java 21).

```java
sealed interface ClaimDecision permits Approved, Rejected, NeedsReview {}
record Approved(BigDecimal amount) implements ClaimDecision {}
record Rejected(String reason) implements ClaimDecision {}
record NeedsReview(String assignee, int priority) implements ClaimDecision {}

String describe(ClaimDecision d) {
    return switch (d) {
        case Approved(var amount) when amount.compareTo(LIMIT) > 0 -> "Approved, needs finance sign-off: " + amount;
        case Approved(var amount)          -> "Approved: " + amount;
        case Rejected(var reason)          -> "Rejected: " + reason;
        case NeedsReview(var who, var p)   -> "Review by " + who + " (priority " + p + ")";
    };   // no default: the compiler knows the list is complete
}
```

- **Records:** immutable data carriers with generated constructor, accessors, `equals`, `hashCode` and `toString`. Validate in a compact constructor.
- **Sealed interfaces and classes:** restrict which types may implement them, so the set of cases is known.
- **Pattern matching for `switch` and record patterns:** deconstruct records in `case` labels, with `when` guards.

The payoff: add a new decision type and every `switch` that does not handle it fails to compile, instead of failing at runtime in a forgotten `if-else` chain. This is a clean alternative to the visitor pattern.
