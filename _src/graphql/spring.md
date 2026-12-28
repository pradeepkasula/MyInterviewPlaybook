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

### Q: How do you secure GraphQL queries, mutations and individual fields in Spring for GraphQL? {coding}
GraphQL has one HTTP endpoint, so URL-based rules can only say "authenticated or not". Authorization moves to the resolvers.

```java
@Configuration
@EnableMethodSecurity
class SecurityConfig {
    @Bean
    SecurityFilterChain chain(HttpSecurity http) throws Exception {
        return http.authorizeHttpRequests(a -> a.requestMatchers("/graphql").authenticated())
                   .oauth2ResourceServer(o -> o.jwt(Customizer.withDefaults()))
                   .build();
    }
}

@Controller
class PolicyController {
    @QueryMapping
    @PreAuthorize("hasAuthority('SCOPE_policy:read')")
    Policy policy(@Argument String id) { return service.find(id); }

    @MutationMapping
    @PreAuthorize("hasRole('UNDERWRITER')")
    Policy approve(@Argument String id) { return service.approve(id); }

    @SchemaMapping(typeName = "Policy", field = "commission")
    @PreAuthorize("hasRole('AGENT_MANAGER')")
    BigDecimal commission(Policy p) { return finance.commissionFor(p); }   // sensitive field
}
```

Points to mention:
- Spring for GraphQL propagates the `SecurityContext` to data fetchers, including async ones, so `@PreAuthorize` works on controller methods.
- Check object-level access in the service (this user may read only their own agency's policies); a role check alone does not stop someone reading another agency's policy by ID.
- An `AccessDeniedException` becomes a `FORBIDDEN` error for that field, and the rest of the response is still returned.
- Apply the same rules to every path to an object: if `Policy` is reachable through `Customer.policies`, that resolver needs the check too.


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

### Q: A GraphQL subscription for claim status updates works locally but drops connections in production behind the load balancer. How do you fix it? {scenario}
Subscriptions use long-lived WebSocket connections (the `graphql-transport-ws` protocol in Spring for GraphQL), and production infrastructure often treats them like short HTTP requests.

Check and fix:
- **Upgrade support:** the load balancer, ingress and any proxy must allow WebSocket upgrades on the path (`spring.graphql.websocket.path=/graphql-ws`). NGINX needs the `Upgrade` and `Connection` headers forwarded.
- **Idle timeouts:** ALB defaults to 60 seconds, and many ingresses close idle connections after 60 seconds too. Have the server or client send keep-alive pings more often than the shortest idle timeout, or raise the idle timeout on the load balancer.
- **Many instances:** an event raised on instance A must reach clients connected to instance B. Publish status changes through Redis pub/sub or Kafka and have every instance forward them to its own subscribers.
- **Deployments and scaling** close connections by design, so clients must reconnect with backoff and resubscribe, and the server should send current state on resubscribe so missed updates are not lost.
- **Authentication:** browsers cannot set headers on WebSocket upgrades, so pass the token in the `connection_init` payload and validate it with a `WebSocketGraphQlInterceptor`.

If clients only need server-to-client updates, server-sent events (supported by Spring for GraphQL) pass through most proxies more easily.
