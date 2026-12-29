---
title_en: REST vs GraphQL Overview
---

## What is it?
- **REST (Representational State Transfer)** = a **style (Architectural style)** of building APIs — every thing has its **own address (URL)**. **Roy Fielding**, 2000.
  - Like a **thali**: ask for `/users/7` and the fixed **whole plate** comes.
- **GraphQL** = a **Query language** for APIs — only one address, and you ask for **just what you need**. **Facebook** (made in 2012, open-source in 2015).
  - Like a **buffet**: take only roti and dal.

## Rules
### 1. The 6 constraints of REST
**Client–Server** · **Stateless** (the server remembers nothing old; each request is complete) · **Cacheable** · **Uniform Interface** · **Layered System** · **Code on Demand** (optional).
- An API that follows all this = **RESTful**.
- **HATEOAS** = the answer itself carries **links** to the next actions (part of the Uniform Interface).

### 2. Main differences (learn by heart)

| | **REST** | **GraphQL** |
|---|---|---|
| Endpoint | **Many** — `/users`, `/orders` | **Only one** — `/graphql` |
| Who decides what comes | **Server** | **Client** |
| **Over-fetching** (too much data) | Happens | **No** |
| **Under-fetching** (too little data → call again) | Happens | **No** |
| Method | GET, POST, PUT, DELETE | Mostly **POST** |
| Errors | HTTP status (404, 500) | Mostly **200** + an `errors` field |
| **Caching** | **Easy** (HTTP) | Hard |
| Schema / types | Optional (OpenAPI) | **Compulsory**, strongly typed |
| Version | `/v1`, `/v2` | No versions; old fields "deprecated" |
| File upload | Easy | Hard |
| When | Simple CRUD, public API | **Mobile**, complex screens, many relations |

### 3. One job, two ways
**REST** — "Ramesh's name and the amounts of his orders":

```text
GET /users/7  → { id, name, email, phone, address, … }   (too much came = over-fetching)
GET /users/7/orders  → [ … ]                                     (second trip = under-fetching)
```

**GraphQL** — just one request:

```graphql
query {
  user(id: 7) {
    name
    orders { amount }
  }
}
```
→ only `name` and `amount` come.

### 4. The 3 operations of GraphQL

| | Meaning | In REST |
|---|---|---|
| **Query** | Read | GET |
| **Mutation** | Change | POST / PUT / DELETE |
| **Subscription** | **Live** updates | WebSocket |

- **Schema** = the agreement of what can be asked · **Resolver** = the function that brings each field's data · `!` = **compulsory** (`String!`).
- **N+1 problem:** 1 list + 1 query for each item → remedy: **DataLoader** (all together).
- Risk: a very deep query tires the server → **depth limit**, query cost.

### 5. Comparison with SOAP

| | REST | SOAP |
|---|---|---|
| What | A style | A **Protocol** (strict) |
| Format | JSON, XML … | **Only XML** |
| Contract | OpenAPI | **WSDL** |
| Security | HTTPS, OAuth | WS-Security |

## Tricks
- **REST = thali, GraphQL = buffet.** Over = too much; Under = too little → **GraphQL solves both**.
- **"One endpoint" → GraphQL**, **"many endpoints" → REST**.
- **Q-M-S:** Query reads, Mutation changes, Subscription is live.
- GraphQL is **not a database** — do not be misled by "Graph / QL" in the name.

## Examples
**Example 1:** A mobile app needs only the name but the API sends 40 fields. Name of the problem? → **Over-fetching**

**Example 2:** 5 APIs must be called for one screen. → **Under-fetching** → 1 request with GraphQL

**Example 3:** To add a new application in GraphQL. → **Mutation**

**Example 4:** Government open data, simple, cached by everyone. Which is better? → **REST** (HTTP caching is easy)
