---
title_gu: API બનાવવી અને જોડવી (API Development & Integration)
title_en: API Development and Integration
section: ta-app-dev
order: 3
marks_weight: 4
---

## આ શું છે?
- **API (Application Programming Interface)** = બે સોફ્ટવેર વચ્ચે **વાત કરવાની નક્કી કરેલી રીત**. હોટેલનો **વેઇટર**: તમે મેનુ જુઓ, ઓર્ડર આપો; રસોડું કેવી રીતે રાંધે એ જાણવાની જરૂર નહીં.
- ઉદાહરણ: ટ્રાવેલ વેબસાઇટ નકશો **Google Maps API** થી, પૈસા **UPI/Payment gateway API** થી, આધારની ચકાસણી **UIDAI API** થી લે.
- **Endpoint** = API નું એક સરનામું: `GET /api/v1/schemes` · **JSON** = ડેટાની આપ-લેનું સાદું લખાણ.

## નિયમ
### 1. JSON vs XML

```json
{ "id": 7, "name": "રમેશ", "active": true, "marks": [36, 48], "address": null }
```

| | **JSON** | **XML** |
|---|---|---|
| પૂરું નામ | JavaScript Object Notation | eXtensible Markup Language |
| વજન | **હળવું** | ભારે (tag) |
| પ્રકાર | string, number, boolean, null, object, array | બધું લખાણ |
| ક્યાં | REST, મોબાઇલ | SOAP, જૂની બેંકિંગ, config |

- JSON ના નિયમ: key **ડબલ અવતરણ** (`"`) માં · છેલ્લે **અલ્પવિરામ નહીં** · **comment નહીં** · તારીખનો પ્રકાર નથી.

### 2. HTTP Method (CRUD) — ખાસ

| Method | કામ | CRUD | Safe? | **Idempotent?** |
|---|---|---|---|---|
| **GET** | વાંચો | Read | ✔ | ✔ |
| **POST** | નવું બનાવો | Create | ✗ | **✗** |
| **PUT** | **આખું** બદલો | Update | ✗ | ✔ |
| **PATCH** | **થોડું** બદલો | Update | ✗ | ✗ (જરૂરી નહીં) |
| **DELETE** | કાઢો | Delete | ✗ | ✔ |

- **Safe** = ડેટા બદલાય નહીં. **Idempotent** = 1 વાર કે 10 વાર, **અંતે સ્થિતિ સરખી**. POST બે વાર દબાવો → **બે અરજી** બની જાય!

### 3. API ના પ્રકાર

| પ્રકાર | કોણ વાપરે |
|---|---|
| **Open / Public** | કોઈ પણ (હવામાન) |
| **Partner** | કરારવાળા ભાગીદાર |
| **Private / Internal** | ફક્ત સંસ્થા |
| **Composite** | ઘણી API એકસાથે |

**રીત પ્રમાણે:** **REST** (HTTP + JSON) · **SOAP** (ફક્ત XML, કડક, WSDL) · **GraphQL** (એક endpoint, જોઈતું જ) · **gRPC** (Google, binary, ઝડપી) · **WebSocket** (બંને દિશા, સતત — chat) · **Webhook** (**ઘટના બને ત્યારે સામેથી** જાણ — "તમને ફોન કરીશું").

### 4. સારી API ડિઝાઇન
- **નામ (Noun), બહુવચન:** `/users/7/orders` ✔ · `/getUserOrders` ✗
- **Versioning:** `/api/v1/…` · **Pagination:** `?page=2&limit=20` · **Filter / Sort**
- સાચો **status code** (201, 400, 404, 429…) · **દસ્તાવેજ: OpenAPI / Swagger**
- **Rate limiting / Throttling** = મિનિટે આટલી જ વિનંતી → વધે તો **429**
- **Pagination, caching (ETag), compression** → ઝડપ

### 5. API સુરક્ષા
- હંમેશા **HTTPS** · **API Key** (એપ ઓળખે), **OAuth 2.0 / JWT** (માણસ ઓળખે) · Input validation · Rate limit · **CORS** (કયું website બોલાવી શકે).
- **OWASP API Top 10 (2023) નંબર 1 = BOLA** (Broken Object Level Authorization): `/orders/101` ને બદલે `/orders/102` લખો અને બીજાનો ઓર્ડર દેખાય.
- **API Gateway** = બધી API નો **એક દરવાજો**: login, rate limit, routing, log (Kong, AWS API Gateway).

### 6. ભારતમાં
- **API Setu** (apisetu.gov.in, NeGD, માર્ચ 2020) = સરકારી API નું મંચ · **Open API Policy (જુલાઈ 2015)** · **India Stack** = Aadhaar, eKYC, eSign, DigiLocker, UPI ની API.
- ચકાસવાનું સાધન: **Postman**, curl, Insomnia.

## ટ્રિક
- **G-P-P-D → R-C-U-D** (Get=Read, Post=Create, Put=Update, Delete).
- **"POST = ટપાલ — બે વાર નાખો તો બે પહોંચે" → Idempotent નહીં.**
- **PUT = આખું ફોર્મ ફરી ભરો; PATCH = એક ખાનું સુધારો (થીગડું).**
- **API = "પૂછો", Webhook = "અમે કહીશું".** Polling (વારંવાર પૂછવું) કરતાં webhook સારું.

## ઉદાહરણ
**ઉદાહરણ 1:** ફક્ત મોબાઇલ નંબર બદલવો છે. કયો method? → **PATCH**

**ઉદાહરણ 2:** પેમેન્ટ પૂરું થાય ત્યારે બેંક તમારા સર્વરને જાણ કરે. → **Webhook**

**ઉદાહરણ 3:** `{name: "Ravi", "age": 25,}` JSON માં કેટલી ભૂલ? → **2** (key ને `" "` નથી; છેલ્લે અલ્પવિરામ)

**ઉદાહરણ 4:** નવી અરજી બની ગઈ. સર્વરે કયો code આપવો? → **201 Created**
