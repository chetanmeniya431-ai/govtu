---
title_gu: સ્ટેક અને ક્યુ (Stack & Queue)
title_en: Stacks and Queues
section: ta-programming
order: 8
marks_weight: 5
---

## આ શું છે?
- **Stack (સ્ટેક)** = થાળીઓનો થપ્પો: **છેલ્લી મૂકી તે પહેલી ઉપાડો** → **LIFO** (Last In, First Out).
- **Queue (ક્યુ)** = રેલવે ટિકિટની લાઇન: **પહેલો આવ્યો તે પહેલો** → **FIFO** (First In, First Out).

<svg viewBox="0 0 320 150" width="320" height="150" role="img" aria-label="સ્ટેક: ઉપરથી push અને pop; ક્યુ: rear થી ઉમેરવું, front થી કાઢવું">
  <path d="M30 20 V120 H100 V20" fill="none" stroke="currentColor" stroke-width="2"/>
  <g fill="#d1fae5" stroke="#059669"><rect x="34" y="95" width="62" height="22"/><rect x="34" y="70" width="62" height="22"/><rect x="34" y="45" width="62" height="22"/></g>
  <g font-size="11" fill="#065f46"><text x="60" y="110">10</text><text x="60" y="85">20</text><text x="60" y="60">30</text></g>
  <text x="104" y="60" font-size="11" fill="currentColor">← Top</text><text x="20" y="140" font-size="11" fill="currentColor">Stack: push/pop ઉપરથી</text>
  <g fill="#d1fae5" stroke="#059669"><rect x="175" y="70" width="34" height="26"/><rect x="211" y="70" width="34" height="26"/><rect x="247" y="70" width="34" height="26"/></g>
  <g font-size="11" fill="#065f46"><text x="185" y="87">10</text><text x="221" y="87">20</text><text x="257" y="87">30</text></g>
  <text x="172" y="62" font-size="11" fill="currentColor">Front</text><text x="252" y="62" font-size="11" fill="currentColor">Rear</text>
  <text x="160" y="115" font-size="11" fill="currentColor">← dequeue</text><text x="240" y="115" font-size="11" fill="currentColor">← enqueue</text>
</svg>

## નિયમ
### 1. Stack ની ક્રિયા (બધી **O(1)**)

| ક્રિયા | કામ |
|---|---|
| **push** | ઉપર મૂકવું — ભરાયેલું હોય તો **Overflow** |
| **pop** | ઉપરથી કાઢવું — ખાલી હોય તો **Underflow** |
| **peek / top** | ઉપરનું જોવું, કાઢવું નહીં |

**Stack ક્યાં વપરાય?** ફંક્શન કૉલ / Recursion · **Undo** · બ્રાઉઝરનું **Back** · **કૌંસ ચકાસવા** · Infix → Postfix · **DFS**.

### 2. Queue ની ક્રિયા (બધી O(1))
- **enqueue** (Rear થી ઉમેરો) · **dequeue** (Front થી કાઢો).
- **ક્યાં વપરાય?** પ્રિન્ટરની લાઇન, **CPU scheduling**, **BFS**, મેસેજ ક્યુ (RabbitMQ, Kafka).

| પ્રકાર | ખાસિયત |
|---|---|
| **Linear queue** | આગળની ખાલી જગ્યા **બગડે** |
| **Circular queue** | છેડો શરૂઆત સાથે જોડાય → જગ્યા ન બગડે |
| **Priority queue** | અગ્રતા મુજબ — **Heap** થી બને |
| **Deque** | **બંને છેડે** ઉમેરો-કાઢો |

**Circular queue (N કદ):** ઉમેરો `rear = (rear + 1) % N` · **ભરેલી:** `(rear + 1) % N == front` · **ખાલી:** `front == rear` → એક ખાનું ખાલી રાખીએ તો મહત્તમ **N − 1** તત્વ.

### 3. Infix, Prefix, Postfix

| રૂપ | ઓપરેટર ક્યાં | A + B |
|---|---|---|
| Infix | વચ્ચે | A + B |
| **Prefix (Polish)** | આગળ | + A B |
| **Postfix (Reverse Polish)** | પાછળ | A B + |

**Infix → Postfix રીત (Stack થી):** અક્ષર સીધો લખો · `(` → push · `)` → `(` સુધી pop · ઓપરેટર → સ્ટેકમાં ઊંચી કે સરખી અગ્રતાવાળા પહેલાં pop, પછી push · અંતે બધું pop. અગ્રતા: `^` > `* /` > `+ -`.

**Postfix ગણવું:** સંખ્યા → push · ઓપરેટર → બે pop, ગણો (**બીજો pop ડાબો**), push.

## ટ્રિક
- **Stack = થાળી, Queue = લાઇન.** DFS → Stack, BFS → Queue ("**B-Q**, **D-S**").
- **Infix → Postfix હાથે ઝડપથી:** બધા કૌંસ મૂકો → ઓપરેટરને તેના કૌંસના **બહાર જમણે** ખસેડો → કૌંસ કાઢો.
- **2 Stack થી Queue બને**, **2 Queue થી Stack બને**.
- push ક્રમ 1, 2, 3 હોય તો **3, 1, 2** pop ક્રમ **અશક્ય** (3 પછી 2 પહેલાં આવે).

## ઉદાહરણ
**ઉદાહરણ 1:** `A + B * C` નું postfix? → B * C પહેલાં: BC* → **ABC\*+**

**ઉદાહરણ 2:** `(A + B) * (C - D)` → AB+ અને CD- → **AB+CD-\***

**ઉદાહરણ 3 (Postfix ગણો):** `6 2 3 + - 3 8 2 / + *`
- 2 + 3 = 5 → 6 − 5 = 1 → 8 / 2 = 4 → 3 + 4 = 7 → 1 × 7 = **7**

**ઉદાહરણ 4:** push(5), push(8), pop(), push(3), push(7), pop(), peek() → ? 
- 5 → 5,8 → 5 → 5,3 → 5,3,7 → 5,3 → peek = **3**

**ઉદાહરણ 5:** N = 6 ની circular queue, front = 4, rear = 2. તત્વ કેટલાં? → (rear − front + N) % N = (2 − 4 + 6) % 6 = **4**
