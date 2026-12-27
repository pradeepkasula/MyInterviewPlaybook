---
track: graphql
slug: spring
title: Spring for GraphQL
mono: SGQL
prefix: GS
order: 2
summary: Building GraphQL APIs in Spring Boot with annotated controllers, batching, validation and testing.
---
## Intermediate

### Q: How do you build a GraphQL endpoint in Spring Boot with Spring for GraphQL? {coding}
Add `spring-boot-starter-graphql` and a web starter, and put the schema in `src/main/resources/graphql/*.graphqls`. Boot exposes `POST /graphql` and can enable the GraphiQL UI (`spring.graphql.graphiql.enabled=true`).

Map schema fields to controller methods:

```java
@Controller
class PolicyController {
    private final PolicyService policies;
    private final ClaimService claims;
    PolicyController(PolicyService policies, ClaimService claims) { this.policies = policies; this.claims = claims; }

    @QueryMapping                                  // Query.policy
    Policy policy(@Argument String id) { return policies.find(id); }

    @MutationMapping                               // Mutation.renewPolicy
    Policy renewPolicy(@Argument String id, @Argument int term) { return policies.renew(id, term); }

    @SchemaMapping(typeName = "Policy", field = "claims")   // Policy.claims, resolved only if requested
    List<Claim> claims(Policy policy) { return claims.forPolicy(policy.id()); }
}
```

- Boot checks at startup that schema fields map to handlers (schema inspection report), which catches typos.
- Use `@Argument` with records or validated input types (`@Valid`) for input objects.
- Handle errors with `@GraphQlExceptionHandler` in a `@ControllerAdvice`.
- Test with `@GraphQlTest` and `GraphQlTester`.

The `claims` mapping as written runs once per policy; for lists, switch it to `@BatchMapping` (see the next questions).

## Experienced

### Q: How does @BatchMapping (DataLoader) remove per-item fetching of nested fields? {coding}
With a plain `@SchemaMapping`, a query for 50 policies with their claims calls the claims resolver 50 times, so 1 + 50 database or service calls. GraphQL makes this easy to hit because clients choose the nesting.

A DataLoader collects all keys requested in one execution level and fetches them in one call. Spring for GraphQL wraps that in `@BatchMapping`:

```java
@BatchMapping(typeName = "Policy", field = "claims")
Map<Policy, List<Claim>> claims(List<Policy> policies) {
    List<String> ids = policies.stream().map(Policy::id).toList();
    Map<String, List<Claim>> byPolicy = claimService.forPolicies(ids);   // one IN query or one batch call
    return policies.stream().collect(Collectors.toMap(p -> p, p -> byPolicy.getOrDefault(p.id(), List.of())));
}
```

Points to mention:
- Return a value for every key, in a `Map` keyed by the parent or a `List` in the same order as the input.
- DataLoaders are per request, so they also deduplicate repeated keys within one query but do not cache across users.
- For remote services, make sure the downstream API has a batch endpoint; batching in GraphQL only helps if the call underneath is batched too.
- For more control (shared loaders, custom batch size), register loaders with `BatchLoaderRegistry`.
