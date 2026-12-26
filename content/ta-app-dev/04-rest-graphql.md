---
title_gu: REST vs GraphQL (સરખામણી)
title_en: REST vs GraphQL Overview
section: ta-app-dev
order: 4
marks_weight: 3
---

## આ શું છે?
- **REST (Representational State Transfer)** = API બનાવવાની **શૈલી (Architectural style)** — દરેક વસ્તુનું **પોતાનું સરનામું (URL)**. રોય ફિલ્ડિંગ (**Roy Fielding**), 2000.
  - **થાળી** જેવું: `/users/7` માગો તો નક્કી કરેલી **આખી થાળી** આવે.
- **GraphQL** = API માટેની **પ્રશ્ન ભાષા (Query language)** — એક જ સરનામું, અને **જોઈએ તે જ** માગો. **Facebook** (2012 માં બનાવ્યું, 2015 માં open-source).
  - **બુફે** જેવું: ફક્ત રોટલી અને દાળ લો.

## નિયમ
### 1. REST ની 6 શરત (Constraints)
**Client–Server** · **Stateless** (સર્વર જૂનું યાદ ન રાખે; દરેક વિનંતી પૂરી) · **Cacheable** · **Uniform Interface** · **Layered System** · **Code on Demand** (વૈકલ્પિક).
- આ બધું પાળે તે API = **RESTful**.
- **HATEOAS** = જવાબમાં જ આગળની ક્રિયાની **લિંક** આવે (Uniform Interface નો ભાગ).

### 2. મુખ્ય તફાવત (ગોખો)

| | **REST** | **GraphQL** |
|---|---|---|
| Endpoint | **ઘણા** — `/users`, `/orders` | **એક જ** — `/graphql` |
| કોણ નક્કી કરે શું આવશે | **સર્વર** | **Client** |
| **Over-fetching** (વધારે ડેટા) | થાય | **ના** |
| **Under-fetching** (ઓછો ડેટા → વારંવાર બોલાવો) | થાય | **ના** |
| Method | GET, POST, PUT, DELETE | મોટેભાગે **POST** |
| ભૂલ | HTTP status (404, 500) | મોટેભાગે **200** + `errors` ખાનું |
| **Caching** | **સહેલું** (HTTP) | અઘરું |
| Schema / પ્રકાર | વૈકલ્પિક (OpenAPI) | **ફરજિયાત**, strongly typed |
| Version | `/v1`, `/v2` | version વગર; જૂનું field "deprecated" |
| ફાઇલ અપલોડ | સહેલું | અઘરું |
| ક્યારે | સાદું CRUD, public API | **મોબાઇલ**, જટિલ સ્ક્રીન, ઘણા સંબંધ |

### 3. એક જ કામ, બે રીત
**REST** — "રમેશનું નામ અને તેના ઓર્ડરની રકમ":

```text
GET /users/7  → { id, name, email, phone, address, … }   (વધારે આવ્યું = over-fetching)
GET /users/7/orders  → [ … ]                                     (બીજો ફેરો = under-fetching)
```

**GraphQL** — એક જ વિનંતી:

```graphql
query {
  user(id: 7) {
    name
    orders { amount }
  }
}
```
→ ફક્ત `name` અને `amount` આવે.

### 4. GraphQL ના 3 કામ

| | અર્થ | REST માં |
|---|---|---|
| **Query** | વાંચવું | GET |
| **Mutation** | બદલવું | POST / PUT / DELETE |
| **Subscription** | **Live** અપડેટ | WebSocket |

- **Schema** = શું મળી શકે તેનો કરાર · **Resolver** = દરેક field નો ડેટા લાવતું function · `!` = **ફરજિયાત** (`String!`).
- **N+1 problem:** 1 યાદી + દરેક માટે 1 query → ઉપાય: **DataLoader** (એકસાથે).
- જોખમ: બહુ ઊંડી query સર્વર થકવે → **depth limit**, query cost.

### 5. SOAP સાથે સરખામણી

| | REST | SOAP |
|---|---|---|
| શું | શૈલી | **Protocol** (કડક) |
| Format | JSON, XML … | **ફક્ત XML** |
| કરાર | OpenAPI | **WSDL** |
| સુરક્ષા | HTTPS, OAuth | WS-Security |

## ટ્રિક
- **REST = થાળી, GraphQL = બુફે.** Over = વધારે; Under = ઓછું → **GraphQL બંને ઉકેલે**.
- **"એક endpoint" → GraphQL**, **"ઘણા endpoint" → REST**.
- **Q-M-S:** Query વાંચે, Mutation બદલે, Subscription live.
- GraphQL **ડેટાબેઝ નથી** — નામમાં "Graph / QL" જોઈ ભૂલ ન કરો.

## ઉદાહરણ
**ઉદાહરણ 1:** મોબાઇલ એપને ફક્ત નામ જોઈએ પણ API 40 field મોકલે. સમસ્યાનું નામ? → **Over-fetching**

**ઉદાહરણ 2:** એક સ્ક્રીન માટે 5 API બોલાવવી પડે. → **Under-fetching** → GraphQL થી 1 વિનંતી

**ઉદાહરણ 3:** GraphQL માં નવી અરજી ઉમેરવી. → **Mutation**

**ઉદાહરણ 4:** સરકારી open data, સાદું, બધા cache કરે. કયું સારું? → **REST** (HTTP caching સહેલું)
