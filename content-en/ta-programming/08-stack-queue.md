---
title_en: Stacks and Queues
---

## What is it?
- **Stack** = a pile of plates: **the last one placed is the first one picked up** → **LIFO** (Last In, First Out).
- **Queue** = a railway ticket line: **first come, first served** → **FIFO** (First In, First Out).

<svg viewBox="0 0 320 150" width="320" height="150" role="img" aria-label="Stack: push and pop at the top; Queue: add at the rear, remove from the front">
  <path d="M30 20 V120 H100 V20" fill="none" stroke="currentColor" stroke-width="2"/>
  <g fill="#d1fae5" stroke="#059669"><rect x="34" y="95" width="62" height="22"/><rect x="34" y="70" width="62" height="22"/><rect x="34" y="45" width="62" height="22"/></g>
  <g font-size="11" fill="#065f46"><text x="60" y="110">10</text><text x="60" y="85">20</text><text x="60" y="60">30</text></g>
  <text x="104" y="60" font-size="11" fill="currentColor">← Top</text><text x="20" y="140" font-size="11" fill="currentColor">Stack: push/pop at top</text>
  <g fill="#d1fae5" stroke="#059669"><rect x="175" y="70" width="34" height="26"/><rect x="211" y="70" width="34" height="26"/><rect x="247" y="70" width="34" height="26"/></g>
  <g font-size="11" fill="#065f46"><text x="185" y="87">10</text><text x="221" y="87">20</text><text x="257" y="87">30</text></g>
  <text x="172" y="62" font-size="11" fill="currentColor">Front</text><text x="252" y="62" font-size="11" fill="currentColor">Rear</text>
  <text x="160" y="115" font-size="11" fill="currentColor">← dequeue</text><text x="240" y="115" font-size="11" fill="currentColor">← enqueue</text>
</svg>

## Rules
### 1. Stack operations (all **O(1)**)

| Operation | What it does |
|---|---|
| **push** | Put on top — if full, **Overflow** |
| **pop** | Remove from the top — if empty, **Underflow** |
| **peek / top** | Look at the top one, do not remove it |

**Where is a Stack used?** Function calls / Recursion · **Undo** · browser **Back** · **checking brackets** · Infix → Postfix · **DFS**.

### 2. Queue operations (all O(1))
- **enqueue** (add at the Rear) · **dequeue** (remove from the Front).
- **Where is it used?** Printer line, **CPU scheduling**, **BFS**, message queues (RabbitMQ, Kafka).

| Type | Feature |
|---|---|
| **Linear queue** | Empty space at the front is **wasted** |
| **Circular queue** | The end joins the start → no space wasted |
| **Priority queue** | By priority — built with a **Heap** |
| **Deque** | Add and remove at **both ends** |

**Circular queue (size N):** add `rear = (rear + 1) % N` · **Full:** `(rear + 1) % N == front` · **Empty:** `front == rear` → if one slot is kept empty, at most **N − 1** elements.

### 3. Infix, Prefix, Postfix

| Form | Where is the operator | A + B |
|---|---|---|
| Infix | In the middle | A + B |
| **Prefix (Polish)** | In front | + A B |
| **Postfix (Reverse Polish)** | At the end | A B + |

**Infix → Postfix method (with a Stack):** write a letter directly · `(` → push · `)` → pop up to `(` · operator → first pop those of higher or equal precedence, then push · at the end pop everything. Precedence: `^` > `* /` > `+ -`.

**Evaluating Postfix:** number → push · operator → pop two, calculate (**the second pop is on the left**), push.

## Tricks
- **Stack = plates, Queue = a line.** DFS → Stack, BFS → Queue ("**B-Q**, **D-S**").
- **Infix → Postfix quickly by hand:** put in all brackets → move each operator **out to the right** of its bracket → remove the brackets.
- **A Queue can be made from 2 Stacks**, **a Stack from 2 Queues**.
- If the push order is 1, 2, 3, the pop order **3, 1, 2** is **impossible** (after 3, 2 comes first).

## Examples
**Example 1:** Postfix of `A + B * C`? → B * C first: BC* → **ABC\*+**

**Example 2:** `(A + B) * (C - D)` → AB+ and CD- → **AB+CD-\***

**Example 3 (Evaluate the Postfix):** `6 2 3 + - 3 8 2 / + *`
- 2 + 3 = 5 → 6 − 5 = 1 → 8 / 2 = 4 → 3 + 4 = 7 → 1 × 7 = **7**

**Example 4:** push(5), push(8), pop(), push(3), push(7), pop(), peek() → ?
- 5 → 5,8 → 5 → 5,3 → 5,3,7 → 5,3 → peek = **3**

**Example 5:** Circular queue with N = 6, front = 4, rear = 2. How many elements? → (rear − front + N) % N = (2 − 4 + 6) % 6 = **4**
