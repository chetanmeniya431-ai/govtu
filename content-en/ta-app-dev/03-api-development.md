---
title_en: API Development and Integration
---

## What is it?
- **API (Application Programming Interface)** = an **agreed way for two pieces of software to talk**. A restaurant's **waiter**: you see the menu and order; you need not know how the kitchen cooks.
- Example: a travel website takes maps from the **Google Maps API**, payment from a **UPI/Payment gateway API**, and Aadhaar checks from the **UIDAI API**.
- **Endpoint** = one address of an API: `GET /api/v1/schemes` · **JSON** = simple text for exchanging data.

## Rules
### 1. JSON vs XML

```json
{ "id": 7, "name": "Ramesh", "active": true, "marks": [36, 48], "address": null }
```

| | **JSON** | **XML** |
|---|---|---|
| Full name | JavaScript Object Notation | eXtensible Markup Language |
| Weight | **Light** | Heavy (tags) |
| Types | string, number, boolean, null, object, array | Everything is text |
| Where | REST, mobile | SOAP, old banking, config |

- JSON rules: keys in **double quotes** (`"`) · **no comma** at the end · **no comments** · no date type.

### 2. HTTP Method (CRUD) — important

| Method | What it does | CRUD | Safe? | **Idempotent?** |
|---|---|---|---|---|
| **GET** | Read | Read | ✔ | ✔ |
| **POST** | Create new | Create | ✗ | **✗** |
| **PUT** | Replace the **whole** | Update | ✗ | ✔ |
| **PATCH** | Change **a part** | Update | ✗ | ✗ (not guaranteed) |
| **DELETE** | Remove | Delete | ✗ | ✔ |

- **Safe** = data does not change. **Idempotent** = 1 time or 10 times, the **final state is the same**. Press POST twice → **two applications** are made!

### 3. Types of API

| Type | Who uses it |
|---|---|
| **Open / Public** | Anyone (weather) |
| **Partner** | Partners with a contract |
| **Private / Internal** | Only the organisation |
| **Composite** | Many APIs together |

**By method:** **REST** (HTTP + JSON) · **SOAP** (only XML, strict, WSDL) · **GraphQL** (one endpoint, only what is wanted) · **gRPC** (Google, binary, fast) · **WebSocket** (both directions, continuous — chat) · **Webhook** (tells you **by itself when an event happens** — "we will call you").

### 4. Good API design
- **Nouns, plural:** `/users/7/orders` ✔ · `/getUserOrders` ✗
- **Versioning:** `/api/v1/…` · **Pagination:** `?page=2&limit=20` · **Filter / Sort**
- Correct **status code** (201, 400, 404, 429…) · **Documents: OpenAPI / Swagger**
- **Rate limiting / Throttling** = only so many requests per minute → more gives **429**
- **Pagination, caching (ETag), compression** → speed

### 5. API security
- Always **HTTPS** · **API Key** (identifies the app), **OAuth 2.0 / JWT** (identifies the person) · Input validation · Rate limit · **CORS** (which website may call it).
- **OWASP API Top 10 (2023) number 1 = BOLA** (Broken Object Level Authorization): type `/orders/102` instead of `/orders/101` and someone else's order appears.
- **API Gateway** = **one door** for all APIs: login, rate limit, routing, log (Kong, AWS API Gateway).

### 6. In India
- **API Setu** (apisetu.gov.in, NeGD, March 2020) = a platform of government APIs · **Open API Policy (July 2015)** · **India Stack** = the APIs of Aadhaar, eKYC, eSign, DigiLocker, UPI.
- Testing tools: **Postman**, curl, Insomnia.

## Tricks
- **G-P-P-D → R-C-U-D** (Get=Read, Post=Create, Put=Update, Delete).
- **"POST = a letter — post it twice and two arrive" → not Idempotent.**
- **PUT = fill the whole form again; PATCH = correct one box (a patch).**
- **API = "you ask", Webhook = "we will tell you".** A webhook is better than Polling (asking again and again).

## Examples
**Example 1:** Only the mobile number is to be changed. Which method? → **PATCH**

**Example 2:** The bank tells your server when the payment is complete. → **Webhook**

**Example 3:** How many errors in the JSON `{name: "Ravi", "age": 25,}`? → **2** (key has no `" "`; comma at the end)

**Example 4:** A new application was created. Which code should the server give? → **201 Created**
