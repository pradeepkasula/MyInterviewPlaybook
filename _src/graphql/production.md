---
track: graphql
slug: production
title: GraphQL in Production
mono: Ops
prefix: GP
order: 3
summary: Protecting a GraphQL API, error handling, caching, observability and schema evolution.
---
## Experienced

### Q: A client sends a deeply nested query that takes your GraphQL server down. How do you protect the API? {scenario}
One request can ask for `policy { claims { policy { claims { ... } } } }` dozens of levels deep, or request thousands of list items, and the server tries to resolve all of it.

Layered defences:
- **Depth limit:** reject queries deeper than, for example, 10 levels before execution. With graphql-java, register `new MaxQueryDepthInstrumentation(10)` as an `Instrumentation` bean; Spring Boot applies it.
- **Complexity or cost limit:** `MaxQueryComplexityInstrumentation` assigns a cost per field (higher for lists and expensive resolvers) and rejects queries over a budget.
- **Pagination required on lists:** no unbounded lists in the schema; use connections with `first` capped at a maximum (Spring for GraphQL supports cursor pagination with `ScrollSubrange`).
- **Timeouts and limits:** an execution timeout, a maximum request size, and limits on aliases and batched operations per request (aliases let one request call the same expensive field 500 times).
- **Persisted queries or an allowlist** for first-party clients: the server only runs query IDs it knows. This is the strongest control for internal apps.
- **Rate limiting by cost,** not by request count, at the gateway.
- **Disable introspection and GraphiQL in production** for non-public APIs, so attackers cannot map the schema easily.

Monitor resolver latency and query cost per client, and alert on rejected queries.

### Q: Clients say GraphQL errors come back with HTTP 200 and their monitoring misses failures. How should errors work? {scenario}
GraphQL over HTTP returns 200 when the request was valid and executed, even if some fields failed, because a response can be partly successful: `data` holds what worked and `errors` lists what did not, with a `path` to each failed field. HTTP 4xx or 5xx is used for requests that could not be executed at all (bad JSON, parse or validation failure with the `application/graphql-response+json` media type, authentication at the gateway).

Make errors useful and observable:
- **Classify errors** with `extensions.classification` (`NOT_FOUND`, `FORBIDDEN`, `BAD_REQUEST`, `INTERNAL_ERROR`). In Spring for GraphQL, use `@GraphQlExceptionHandler` or a `DataFetcherExceptionResolverAdapter` to map exceptions to `GraphQLError` with the right `ErrorType`, and never leak stack traces.
- **Model expected business failures in the schema** when clients must act on them, for example a `RenewPolicyResult` union of `Policy | PolicyNotRenewable`, rather than only as errors.
- **Monitor the right signal:** count responses with a non-empty `errors` array, by operation name and classification, with Micrometer's GraphQL metrics (`graphql.request`, `graphql.datafetcher`) and tracing. Require clients to send an operation name so dashboards are readable.
- **Tell clients to check `errors`,** not just the status code, and document which fields can be null when a part fails.

### Q: How do you evolve a GraphQL schema without versioning, and remove fields safely? {theory}
GraphQL APIs usually avoid `/v2` endpoints. Because clients ask only for the fields they use, you can add freely and remove carefully.

- **Additive changes are safe:** new types, new fields, new optional arguments, new enum values (if clients handle unknown values).
- **Breaking changes:** removing or renaming a field, changing a type or nullability (making a nullable output non-null is usually safe, the reverse is not), making an argument required.

Process for removing or renaming a field:
1. Add the replacement field and mark the old one: `premium: Float @deprecated(reason: "Use premiumAmount, which includes currency")`.
2. Measure usage per field and client with field-level metrics or the operations log (persisted queries make this exact).
3. Contact the remaining clients and agree a date.
4. Remove the field once usage is zero, or after the published deprecation period.

Supporting practices: run a schema diff in CI (for example GraphQL Inspector) that fails the build on unapproved breaking changes, require named operations so usage can be traced, and design new fields with room to grow (an object `Money { amount currency }` rather than a bare `Float`).

### Q: GraphQL responses cannot be cached by the CDN because every request is a POST. How do you add caching? {scenario}
HTTP caches key on the URL and method, and a POST to `/graphql` with the query in the body looks the same every time.

Options, from the edge inward:
- **Persisted queries over GET:** clients send a query hash and variables, for example `GET /graphql?id=abc123&variables={"id":"P-100"}`. The server looks up the stored query. Now the URL identifies the request, so a CDN can cache public data with `Cache-Control`. Automatic persisted queries (APQ) register unknown hashes on first use.
- **Set cache headers deliberately:** compute `Cache-Control` from the fields in the response (the shortest max-age of any field, and `private` or `no-store` if any field is user-specific). Never let a CDN cache an authenticated response that varies by user.
- **Server-side caching:** cache expensive resolver results (a rate table, product catalogue) with Spring Cache and Redis, keyed by arguments, and keep per-request DataLoader caching for duplicate keys within a query.
- **Client-side normalized cache:** Apollo Client or Relay cache objects by `__typename` and `id`, so many screens read from memory instead of the network.

Pick based on the data: shared public data benefits most from the CDN; personalized data relies on server and client caches.
