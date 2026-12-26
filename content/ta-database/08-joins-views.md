---
title_gu: JOIN અને VIEW
title_en: Joins and Views
section: ta-database
order: 8
marks_weight: 5
---

## આ શું છે?
- **JOIN (જોઇન)** = બે ટેબલને **સામાન્ય કૉલમથી જોડીને** એક જવાબ મેળવવો. કર્મચારીની યાદીમાં વિભાગનો નંબર છે, નામ બીજા ટેબલમાં છે → જોડો.
- **VIEW (વ્યૂ)** = સાચવેલી query — **કાલ્પનિક (Virtual) ટેબલ**. બારી જેવી: ડેટા અંદરના ટેબલમાં, બારીમાંથી ફક્ત જોઈતો ભાગ દેખાય.

આખા પાનામાં:

**emp**

| id | name | dept_id |
|---|---|---|
| 1 | Asha | 10 |
| 2 | Bharat | 20 |
| 3 | Chetna | 10 |
| 4 | Dev | NULL |

**dept**

| dept_id | dname |
|---|---|
| 10 | IT |
| 20 | HR |
| 30 | FIN |

## નિયમ
### 1. JOIN ના પ્રકાર (અગત્યનું)

| JOIN | શું આવે | અહીં કેટલી હાર |
|---|---|---|
| **INNER JOIN** | ફક્ત **મેળ ખાતી** | **3** (1, 2, 3) |
| **LEFT JOIN** | **ડાબાની બધી** + જમણાની મેળવાળી (નહીં તો NULL) | **4** (Dev, NULL) |
| **RIGHT JOIN** | **જમણાની બધી** + ડાબાની મેળવાળી | **4** (NULL, FIN) |
| **FULL OUTER JOIN** | **બંનેની બધી** | **5** |
| **CROSS JOIN** | દરેક × દરેક (**Cartesian product**) | 4 × 3 = **12** |
| **SELF JOIN** | ટેબલ પોતાની સાથે | કર્મચારી – મેનેજર |
| **NATURAL JOIN** | સરખા **નામ**ની કૉલમ પર આપમેળે | 3 |

- **MySQL માં FULL OUTER JOIN નથી** → LEFT `UNION` RIGHT.

<svg viewBox="0 0 330 92" width="330" height="92" role="img" aria-label="જોઇન: inner વચ્ચેનો ભાગ, left ડાબું આખું, right જમણું આખું, full બંને">
  <defs><clipPath id="ja"><circle cx="32" cy="35" r="22"/></clipPath></defs>
  <g fill="none" stroke="#059669"><circle cx="32" cy="35" r="22"/><circle cx="56" cy="35" r="22"/></g><circle cx="56" cy="35" r="22" fill="#6ee7b7" clip-path="url(#ja)"/>
  <circle cx="114" cy="35" r="22" fill="#6ee7b7" stroke="#059669"/><circle cx="138" cy="35" r="22" fill="none" stroke="#059669"/>
  <circle cx="220" cy="35" r="22" fill="#6ee7b7" stroke="#059669"/><circle cx="196" cy="35" r="22" fill="none" stroke="#059669"/>
  <circle cx="276" cy="35" r="22" fill="#6ee7b7" stroke="#059669"/><circle cx="300" cy="35" r="22" fill="#6ee7b7" stroke="#059669"/>
  <g font-size="11" fill="currentColor" text-anchor="middle"><text x="44" y="78">INNER</text><text x="126" y="78">LEFT</text><text x="208" y="78">RIGHT</text><text x="288" y="78">FULL</text></g>
</svg>

### 2. લખવાની રીત

```sql
SELECT e.name, d.dname
FROM emp e
LEFT JOIN dept d ON e.dept_id = d.dept_id;
-- Asha IT · Bharat HR · Chetna IT · Dev NULL

-- જે વિભાગમાં કોઈ નથી (Anti-join)
SELECT d.dname FROM dept d
LEFT JOIN emp e ON e.dept_id = d.dept_id
WHERE e.id IS NULL;  -- FIN

-- Self join: કર્મચારી અને તેનો મેનેજર
SELECT a.name, b.name AS manager FROM staff a JOIN staff b ON a.manager_id = b.id;
```
- **Equi-join** = `=` થી · **Theta / Non-equi join** = `<`, `>`, BETWEEN થી.
- LEFT JOIN માં જમણા ટેબલની શરત **ON માં** મૂકો; **WHERE માં** મૂકો તો LEFT JOIN **INNER જેવો** થઈ જાય.

### 3. VIEW

```sql
CREATE VIEW it_staff AS
SELECT id, name FROM emp WHERE dept_id = 10;

SELECT * FROM it_staff;  -- Asha, Chetna
DROP VIEW it_staff;
```

| ફાયદો | કેવી રીતે |
|---|---|
| **સુરક્ષા** | પગાર કૉલમ છુપાવો |
| **સરળતા** | લાંબી query એક નામે |
| **સ્વતંત્રતા** | અંદરનું ટેબલ બદલાય, view એ જ |

| | **View** | **Materialized View** |
|---|---|---|
| ડેટા સચવાય? | **ના** — દર વખતે query ચાલે | **હા** — ડિસ્ક પર |
| તાજું | હંમેશા | **REFRESH** કરવું પડે |
| ઝડપ | મૂળ જેટલી | **ઝડપી** |
| ક્યાં | રોજનું | Data warehouse, રિપોર્ટ |

- **Updatable view:** એક ટેબલ, **GROUP BY / DISTINCT / Aggregate / UNION વગર** → INSERT/UPDATE થાય. `WITH CHECK OPTION` = view ની શરત તોડે એવું ન ઉમેરાય.

## ટ્રિક
- **INNER = બંનેમાં હોય; LEFT = ડાબો આખો; RIGHT = જમણો આખો; FULL = બધું.**
- હારની ગણતરી: LEFT = INNER + ડાબાની **મેળ વગરની**. FULL = INNER + ડાબાની + જમણાની મેળ વગરની.
- **NULL ક્યારેય NULL સાથે મેળ ખાતું નથી** (`NULL = NULL` સાચું નથી).
- CROSS = **ગુણાકાર**. `FROM a, b` (WHERE વગર) = CROSS JOIN.

## ઉદાહરણ
**ઉદાહરણ 1:** A માં 5 હાર, B માં 4. CROSS JOIN? → **20**

**ઉદાહરણ 2:** A.x = 1, 2, 2, 3 અને B.x = 2, 2, 4. INNER JOIN માં હાર? → 2-2 ની જોડી: 2 × 2 = **4**. LEFT? 4 + (1, 3) = **6**. FULL? 6 + (4) = **7**

**ઉદાહરણ 3:** બધા વિદ્યાર્થી બતાવવા, ભલે ફી ન ભરી હોય. → **LEFT JOIN** (student ડાબે)

**ઉદાહરણ 4:** ક્લાર્કને પગાર સિવાયની કૉલમ આપવી. → **VIEW** બનાવી તેના પર GRANT
