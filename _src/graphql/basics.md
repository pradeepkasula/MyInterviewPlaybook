---
track: graphql
slug: basics
title: GraphQL Fundamentals
mono: GQL
prefix: GB
order: 1
summary: Schema, types, queries, mutations, subscriptions, resolvers and how a GraphQL request is executed.
---
## Beginner

### Q: What are a GraphQL schema, queries, mutations and subscriptions? {theory}
- **Schema:** the contract, written in SDL. It defines types and the entry points `Query`, `Mutation` and `Subscription`. Clients can only ask for what the schema declares, and they can read it through introspection.
- **Query:** reads data. The client chooses exactly which fields it wants, including nested objects, in one request.
- **Mutation:** changes data and returns a result the client can select from. Top-level mutation fields in one request run one after another.
- **Subscription:** a long-lived operation (usually over WebSocket) where the server pushes events, such as a status change.

```graphql
type Query    { policy(id: ID!): Policy }
type Mutation { renewPolicy(id: ID!, term: Int!): Policy! }
type Subscription { claimStatusChanged(claimId: ID!): Claim! }

type Policy { id: ID!  holder: String!  premium: Float!  claims: [Claim!]! }
type Claim  { id: ID!  status: ClaimStatus! }
enum ClaimStatus { OPEN APPROVED REJECTED }
```

```graphql
query { policy(id: "P-100") { holder premium claims { id status } } }
```

`!` means non-null. Each field is backed by a **resolver** (a data fetcher) on the server, which is why one request can gather data from several sources, and also why performance needs care.
