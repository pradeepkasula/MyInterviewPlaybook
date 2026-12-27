---
track: hibernate
slug: mapping
title: Entity Mapping and Lifecycle
mono: Map
prefix: HM
order: 1
summary: Entity states and EntityManager operations, identifiers, associations, inheritance strategies and embeddables.
---
## Beginner

### Q: What is the difference between persist(), merge() and Hibernate's save()? {theory}
- **`persist(entity)`** (JPA): makes a new, transient instance managed. The same object is now tracked and is inserted at flush. Calling it on a detached entity throws an exception. Returns `void`.
- **`merge(entity)`** (JPA): copies the state of a detached (or new) object onto a managed instance, loading it first if needed, and **returns that managed instance**. The object you passed in stays detached, so keep using the returned one.
- **`save(entity)`** (old Hibernate `Session` API): like persist but returns the generated ID and may insert immediately. It is deprecated in Hibernate 6; use `persist`.

```java
Policy p = new Policy("P-100");
em.persist(p);                    // p is managed

Policy detached = loadedEarlierInAnotherTransaction();
detached.setStatus(ACTIVE);
Policy managed = em.merge(detached);   // changes apply to 'managed'
```

Spring Data's `repository.save()` calls `persist` when the entity looks new (null ID, or `isNew()` true) and `merge` otherwise. With assigned IDs, that means an extra SELECT before each insert unless you implement `Persistable`.

## Intermediate

### Q: Compare the JPA inheritance strategies SINGLE_TABLE, JOINED and TABLE_PER_CLASS. Which do you choose? {theory}
| Strategy | Tables | Reads | Writes | Constraints |
|---|---|---|---|---|
| `SINGLE_TABLE` (default) | one table with a discriminator column | fastest, no joins | one insert | subclass columns must be nullable |
| `JOINED` | parent table plus one table per subclass | joins on every polymorphic query | inserts into two or more tables | normalized, NOT NULL possible |
| `TABLE_PER_CLASS` | one full table per concrete class | polymorphic queries need UNION | one insert | no shared FK to the parent; IDs must be unique across tables |

```java
@Entity
@Inheritance(strategy = InheritanceType.SINGLE_TABLE)
@DiscriminatorColumn(name = "policy_type")
abstract class Policy { @Id @GeneratedValue Long id; String holder; }

@Entity @DiscriminatorValue("LIFE")
class LifePolicy extends Policy { BigDecimal sumAssured; }
```

Rule of thumb: `SINGLE_TABLE` for a few subclasses with few extra fields and many polymorphic queries; `JOINED` when subclasses have many fields, need NOT NULL constraints, or the schema is shared with other systems. Avoid `TABLE_PER_CLASS` for polymorphic queries. If you never query the parent type, a `@MappedSuperclass` (shared fields, no inheritance in queries) is often simpler than any of them.

## Experienced

### Q: You JOIN FETCH two collections of an entity and get a MultipleBagFetchException or duplicated rows. Why, and how do you fix it? {scenario}
Fetching two collections in one SQL query produces a **cartesian product**: a claim with 10 documents and 20 notes returns 200 rows. Hibernate cannot rebuild two `List` (bag) collections from that, so it throws `MultipleBagFetchException`. Changing them to `Set` silences the error but still pulls the 200 rows, which becomes very slow for large collections.

Fixes, best first:
- **Fetch one collection per query.** Load the parents with the first collection fetched, then run a second query that fetches the second collection for the same IDs; the persistence context merges them.

```java
List<Claim> claims = em.createQuery(
    "select distinct c from Claim c left join fetch c.documents where c.id in :ids", Claim.class)
    .setParameter("ids", ids).getResultList();
em.createQuery(
    "select distinct c from Claim c left join fetch c.notes where c in :claims", Claim.class)
    .setParameter("claims", claims).getResultList();
```

- **Batch fetching:** `@BatchSize(size = 50)` on the collections, or `hibernate.default_batch_fetch_size=50`, loads lazy collections in groups with `IN` queries instead of one query per parent.
- **DTO projections** when the screen needs only a few fields.

Also avoid `JOIN FETCH` combined with pagination on a collection: Hibernate applies the limit in memory and warns (HHH90003004). Page the parent IDs first, then fetch.
