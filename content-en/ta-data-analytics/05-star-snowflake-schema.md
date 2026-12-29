---
title_en: Star, Snowflake and Fact Constellation Schemas
---

## What is it?
- Two kinds of tables in a Data Warehouse:
  - **Fact Table** = events that **can be counted** — sales amount, number. **"How much?"**
  - **Dimension Table** = their **identity** — who, where, when, what.
- 3 plans for joining these two: **Star**, **Snowflake**, **Fact Constellation** (many stars).

## Rules
### 1. Fact vs Dimension

| | **Fact Table** | **Dimension Table** |
|---|---|---|
| What | **Measure** (amount, number) + foreign keys | Description (name, city, month) |
| Rows | **Very many** (crores) | Few |
| Columns | Few | More |
| Where | **In the middle** | Around |
| Example | `sales(date_id, shop_id, item_id, qty, amount)` | `shop(shop_id, name, city, district)` |

- **Grain** = **how fine** one row is (one bill? one day?) — **the very first decision**.
- Measure: **Additive** (amount — can be added everywhere), **Semi-additive** (balance — not over time), **Non-additive** (percent, price).
- **Factless fact** = only an event (attendance), no number.
- **Surrogate key** = a meaningless number given by the warehouse itself (1, 2, 3 …) · the key of the original system (employee no.) = **Natural / Business key**.

### 2. Star vs Snowflake (important)

| | **Star Schema** | **Snowflake Schema** |
|---|---|---|
| Shape | fact in the middle, dimensions **directly** | dimensions also have **sub-tables** |
| Dimension | **Denormalized** | **Normalized** |
| JOIN | **Fewer** | More |
| Speed | **Fast** | Slow |
| Space | More (repetition) | **Less** |
| To understand | **Easy** | Hard |
| Example | shop: city, district in the same table | shop → city → district separate |

### 3. Fact Constellation (Galaxy Schema)
- **Two or more fact tables** with **shared** dimensions (**Conformed dimensions**). Example: `sales` and `returns` both use `date`, `item`.
- For a large organisation, a whole enterprise warehouse; the most **complex**.

<svg viewBox="0 0 330 150" width="330" height="150" role="img" aria-label="Star on the left, snowflake in the middle, constellation on the right">
  <g stroke="currentColor"><line x1="52" y1="62" x2="20" y2="25"/><line x1="52" y1="62" x2="86" y2="25"/><line x1="52" y1="62" x2="20" y2="100"/><line x1="52" y1="62" x2="86" y2="100"/>
  <line x1="162" y1="62" x2="135" y2="32"/><line x1="162" y1="62" x2="190" y2="32"/><line x1="162" y1="62" x2="190" y2="96"/><line x1="190" y1="32" x2="208" y2="12"/><line x1="190" y1="96" x2="212" y2="116"/><line x1="135" y1="32" x2="118" y2="12"/>
  <line x1="258" y1="40" x2="290" y2="66"/><line x1="312" y1="92" x2="290" y2="66"/><line x1="258" y1="40" x2="252" y2="92"/><line x1="312" y1="92" x2="252" y2="92"/><line x1="258" y1="40" x2="306" y2="22"/></g>
  <g fill="#059669"><rect x="40" y="52" width="24" height="20"/><rect x="150" y="52" width="24" height="20"/><rect x="246" y="30" width="24" height="20"/><rect x="300" y="82" width="24" height="20"/></g>
  <g fill="#d1fae5" stroke="#059669"><circle cx="20" cy="25" r="9"/><circle cx="86" cy="25" r="9"/><circle cx="20" cy="100" r="9"/><circle cx="86" cy="100" r="9"/><circle cx="135" cy="32" r="9"/><circle cx="190" cy="32" r="9"/><circle cx="190" cy="96" r="9"/><circle cx="208" cy="12" r="6"/><circle cx="212" cy="116" r="6"/><circle cx="118" cy="12" r="6"/><circle cx="290" cy="66" r="9"/><circle cx="252" cy="92" r="9"/><circle cx="306" cy="22" r="9"/></g>
  <g font-size="11" fill="currentColor" text-anchor="middle"><text x="52" y="136">Star</text><text x="164" y="136">Snowflake</text><text x="284" y="136">Constellation</text><text x="52" y="147" font-size="9">■ = Fact ● = Dimension</text></g>
</svg>

### 4. SCD — when a Dimension changes (Slowly Changing Dimension)

| Type | Method | History? |
|---|---|---|
| **Type 1** | **Overwrite** | No |
| **Type 2** | **New row** (from–to dates) | **Full** — most used |
| Type 3 | **New column** (old, new) | Only the last |

## Tricks
- **Fact = figures (how much), Dimension = questions (who-where-when).**
- **Star = a simple star, fast; Snowflake = branch after branch, normalized; Constellation = many stars (many facts).**
- "**Normalized dimension**" → **Snowflake**. "**Shared dimensions, multiple facts**" → **Fact Constellation / Galaxy**.
- Star = S = Speed.

## Examples
**Example 1:** Customer → city → district → state in separate tables. Which schema? → **Snowflake**

**Example 2:** In which table is `quantity_sold`? → **Fact Table**

**Example 3:** An employee's department changed; old reports must show the old department. → **SCD Type 2**

**Example 4:** Purchase and sales are two facts; `date` and `product` are shared. → **Fact Constellation**
