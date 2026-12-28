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

### Q: What does @GeneratedValue do, and which ID strategy should you use with PostgreSQL? {theory}
`@GeneratedValue` tells JPA that the database or Hibernate assigns the primary key. The strategy decides how:

- **`IDENTITY`:** the database fills the key on insert (PostgreSQL `GENERATED ... AS IDENTITY`, MySQL `AUTO_INCREMENT`). Hibernate must run each insert immediately to learn the ID, which **disables JDBC insert batching**.
- **`SEQUENCE`:** Hibernate gets IDs from a database sequence before inserting. With an allocation size it reserves a block of IDs per round trip, and inserts can be batched.
- **`TABLE`:** emulates a sequence with a table and row locks. Slow; avoid.
- **`UUID`** (`@GeneratedValue(strategy = GenerationType.UUID)` in JPA 3.1): generated in the application, no round trip, but larger keys; random UUIDs scatter index inserts (time-ordered UUIDv7 avoids that).

For PostgreSQL, use `SEQUENCE` with an allocation size that matches the sequence's increment:

```java
@Id
@GeneratedValue(strategy = GenerationType.SEQUENCE, generator = "policy_seq")
@SequenceGenerator(name = "policy_seq", sequenceName = "policy_seq", allocationSize = 50)
private Long id;
```

```sql
create sequence policy_seq increment by 50;
```

A mismatch between `allocationSize` and `increment by` causes duplicate key errors or gaps, so keep them equal and create the sequence in your migration scripts.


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

### Q: How do you map a many-to-many relationship that needs extra columns, such as a role and start date? {coding}
`@ManyToMany` with a plain join table cannot hold extra columns. Model the link as its own entity with two `@ManyToOne` sides.

```java
@Entity
class PolicyParty {
    @EmbeddedId PolicyPartyId id = new PolicyPartyId();

    @ManyToOne(fetch = FetchType.LAZY) @MapsId("policyId") Policy policy;
    @ManyToOne(fetch = FetchType.LAZY) @MapsId("partyId")  Party party;

    @Enumerated(EnumType.STRING) PartyRole role;   // OWNER, INSURED, BENEFICIARY
    LocalDate startDate;
}

@Embeddable
record PolicyPartyId(Long policyId, Long partyId) implements Serializable {
    PolicyPartyId() { this(null, null); }
}

@Entity
class Policy {
    @Id @GeneratedValue Long id;
    @OneToMany(mappedBy = "policy", cascade = CascadeType.ALL, orphanRemoval = true)
    List<PolicyParty> parties = new ArrayList<>();

    void addParty(Party party, PartyRole role, LocalDate start) {
        PolicyParty link = new PolicyParty();
        link.policy = this; link.party = party; link.role = role; link.startDate = start;
        parties.add(link);
    }
}
```

Points to mention: keep both sides consistent with helper methods; if the same pair can appear with different roles, use a surrogate key (`@Id @GeneratedValue`) plus a unique constraint instead of the composite key; and even a "plain" many-to-many often grows extra columns later, so many teams model the join entity from the start. Avoid `@ManyToMany` with `List` and `CascadeType.REMOVE`, which deletes and reinserts rows or removes shared entities.

### Q: Deleting a parent entity fails with a foreign key error, or deletes far more than expected. How do you get cascades and orphanRemoval right? {scenario}
**Foreign key violation:** the database still has child rows pointing to the parent. Either the association has no cascade for remove, or the children are not loaded into the relationship Hibernate knows about (another table references the parent without a mapped collection).

**Deleting too much:** `CascadeType.ALL` or `REMOVE` on an association to a shared entity (for example `@ManyToOne(cascade = ALL)` from a claim to its policy, or on a many-to-many) deletes data that other rows still use.

Rules that avoid both:
- Cascade only from a parent to children it owns: `@OneToMany(mappedBy = "claim", cascade = ALL, orphanRemoval = true)` for claim to claim lines. Never cascade from a child to a parent, or across many-to-many.
- `orphanRemoval = true` deletes a child when it is removed from the collection; cascade `REMOVE` deletes children when the parent is deleted. Owned children usually want both.
- For large child sets, a cascaded delete loads and deletes each child one by one. Use a bulk delete (`delete from ClaimLine l where l.claim.id = :id`) followed by deleting the parent, or `ON DELETE CASCADE` in the schema with `@OnDelete(action = OnDeleteAction.CASCADE)` so Hibernate knows.
- For references from other aggregates, block deletion with a clear business error, or use soft delete (a status or `deleted_at` column) when history must be kept, which is common in insurance.

Test deletes against a realistic data set with real foreign keys, not an H2 schema generated without them.
