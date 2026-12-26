---
title_gu: લિંક્ડ લિસ્ટ (Linked List)
title_en: Linked Lists
section: ta-programming
order: 9
marks_weight: 4
---

## આ શું છે?
- **Linked List** = તત્વો (**Node**) મેમરીમાં **વિખરાયેલાં**, પણ દરેક node **આગળના node નું સરનામું** રાખે. ખજાનાની શોધ જેવું: દરેક ચિઠ્ઠીમાં આગળની ચિઠ્ઠીનું સ્થાન.
- **Node = Data + Next (pointer)**. પહેલા node નું સરનામું = **Head**. છેલ્લાનો next = **NULL**.

<svg viewBox="0 0 330 70" width="330" height="70" role="img" aria-label="લિંક્ડ લિસ્ટ: head થી 10, 20, 30, NULL">
  <text x="5" y="38" font-size="11" fill="currentColor">Head →</text>
  <g fill="#d1fae5" stroke="#059669"><rect x="55" y="20" width="60" height="28"/><rect x="145" y="20" width="60" height="28"/><rect x="235" y="20" width="60" height="28"/></g>
  <g stroke="#059669"><line x1="90" y1="20" x2="90" y2="48"/><line x1="180" y1="20" x2="180" y2="48"/><line x1="270" y1="20" x2="270" y2="48"/></g>
  <g font-size="12" fill="#065f46"><text x="64" y="39">10</text><text x="154" y="39">20</text><text x="244" y="39">30</text><text x="98" y="39">•</text><text x="188" y="39">•</text><text x="277" y="38">✗</text></g>
  <g stroke="currentColor"><path d="M103 34 H143 M137 30 L143 34 L137 38" fill="none"/><path d="M193 34 H233 M227 30 L233 34 L227 38" fill="none"/></g>
</svg>

## નિયમ
### 1. Array vs Linked List (ખાસ)

| | Array | Linked List |
|---|---|---|
| મેમરી | અડીને (Contiguous) | વિખરાયેલી |
| **i મું તત્વ** | **O(1)** | **O(n)** |
| **શરૂઆતમાં ઉમેરવું** | O(n) | **O(1)** |
| વચ્ચે ઉમેરવું (સ્થાન ખબર) | O(n) | **O(1)** |
| વધારાની જગ્યા | નહીં | **pointer** ની |
| Binary Search | ✔ | ✗ (સીધો index નથી) |
| Cache | ઝડપી | ધીમું |

### 2. પ્રકાર

| પ્રકાર | pointer |
|---|---|
| **Singly** | ફક્ત next — એક દિશા |
| **Doubly** | prev + next — બંને દિશા; કાઢવું સહેલું |
| **Circular** | છેલ્લો → પહેલા સાથે જોડાયેલો (NULL નહીં) — Round Robin |

### 3. મુખ્ય ક્રિયાઓ

```c
struct Node { int data; struct Node* next; };

// શરૂઆતમાં ઉમેરવું — O(1): પહેલાં નવાનું next, પછી head
newNode->next = head;
head = newNode;
```

| ક્રિયા | Singly | Doubly |
|---|---|---|
| શરૂઆતમાં ઉમેરો | O(1) | O(1) |
| અંતે ઉમેરો (tail pointer હોય) | O(1) | O(1) |
| **છેલ્લું કાઢો** | **O(n)** (પહેલાનો શોધવો પડે) | **O(1)** |
| શોધો | O(n) | O(n) |

**ઊલટાવવું (Reverse) — 3 pointer:** prev = NULL → cur → next સાચવો → `cur->next = prev` → prev, cur આગળ. સમય O(n), જગ્યા O(1).

### 4. બે pointer ની ટેકનિક
- **વચલો node:** slow 1 પગલું, fast 2 પગલાં; fast છેડે → slow વચ્ચે.
- **ચક્ર (Loop) શોધવું — Floyd (કાચબો અને સસલું):** slow અને fast **મળે** → loop છે.

## ટ્રિક
- નવો node જોડતી વખતે ક્રમ: **"પહેલાં નવાનો હાથ, પછી જૂનાનો"** — ઊલટું કરો તો બાકીની યાદી ખોવાય.
- **"વારંવાર વાંચવું → Array; વારંવાર ઉમેરવું-કાઢવું → Linked List".**
- Stack → Linked List માં **head** થી push/pop (O(1)).

## ઉદાહરણ
**ઉદાહરણ 1:** 1 લાખ તત્વની singly linked list માં 50,000 મું તત્વ વાંચવા? → head થી ચાલવું → **O(n)**

**ઉદાહરણ 2:** Doubly linked list ના દરેક node માં કેટલા pointer? → **2** (prev, next)

**ઉદાહરણ 3:** મ્યુઝિક પ્લેયરમાં "Next, Previous, Repeat all" માટે યોગ્ય? → **Circular Doubly Linked List**

**ઉદાહરણ 4:** યાદી 1→2→3→4→5 પર slow = 1 પગલું, fast = 2 પગલાં. fast છેડે હોય ત્યારે slow? → **3** (વચલો)
