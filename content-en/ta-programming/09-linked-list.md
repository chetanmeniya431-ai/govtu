---
title_en: Linked Lists
---

## What is it?
- **Linked List** = the elements (**Nodes**) are **scattered** in memory, but each node keeps the **address of the next node**. Like a treasure hunt: each slip tells where the next slip is.
- **Node = Data + Next (pointer)**. Address of the first node = **Head**. The last one's next = **NULL**.

<svg viewBox="0 0 330 70" width="330" height="70" role="img" aria-label="Linked list: from head to 10, 20, 30, NULL">
  <text x="5" y="38" font-size="11" fill="currentColor">Head →</text>
  <g fill="#d1fae5" stroke="#059669"><rect x="55" y="20" width="60" height="28"/><rect x="145" y="20" width="60" height="28"/><rect x="235" y="20" width="60" height="28"/></g>
  <g stroke="#059669"><line x1="90" y1="20" x2="90" y2="48"/><line x1="180" y1="20" x2="180" y2="48"/><line x1="270" y1="20" x2="270" y2="48"/></g>
  <g font-size="12" fill="#065f46"><text x="64" y="39">10</text><text x="154" y="39">20</text><text x="244" y="39">30</text><text x="98" y="39">•</text><text x="188" y="39">•</text><text x="277" y="38">✗</text></g>
  <g stroke="currentColor"><path d="M103 34 H143 M137 30 L143 34 L137 38" fill="none"/><path d="M193 34 H233 M227 30 L233 34 L227 38" fill="none"/></g>
</svg>

## Rules
### 1. Array vs Linked List (important)

| | Array | Linked List |
|---|---|---|
| Memory | Side by side (Contiguous) | Scattered |
| **i-th element** | **O(1)** | **O(n)** |
| **Insert at the start** | O(n) | **O(1)** |
| Insert in the middle (position known) | O(n) | **O(1)** |
| Extra space | None | For the **pointer** |
| Binary Search | ✔ | ✗ (no direct index) |
| Cache | Fast | Slow |

### 2. Types

| Type | pointer |
|---|---|
| **Singly** | Only next — one direction |
| **Doubly** | prev + next — both directions; easy to delete |
| **Circular** | Last joined → to the first (no NULL) — Round Robin |

### 3. Main operations

```c
struct Node { int data; struct Node* next; };

// Insert at the start — O(1): first the new node's next, then head
newNode->next = head;
head = newNode;
```

| Operation | Singly | Doubly |
|---|---|---|
| Insert at the start | O(1) | O(1) |
| Insert at the end (with a tail pointer) | O(1) | O(1) |
| **Delete the last** | **O(n)** (must find the one before it) | **O(1)** |
| Search | O(n) | O(n) |

**Reverse — 3 pointers:** prev = NULL → cur → save next → `cur->next = prev` → move prev and cur ahead. Time O(n), space O(1).

### 4. Two-pointer technique
- **Middle node:** slow moves 1 step, fast 2 steps; when fast reaches the end → slow is in the middle.
- **Finding a Loop — Floyd (tortoise and hare):** if slow and fast **meet** → there is a loop.

## Tricks
- Order when joining a new node: **"first the new one's hand, then the old one's"** — do it the other way and the rest of the list is lost.
- **"Frequent reading → Array; frequent insert-delete → Linked List".**
- Stack → in a Linked List, push/pop at the **head** (O(1)).

## Examples
**Example 1:** To read the 50,000th element of a singly linked list of 1 lakh elements? → walk from the head → **O(n)**

**Example 2:** How many pointers in each node of a Doubly linked list? → **2** (prev, next)

**Example 3:** Suitable for "Next, Previous, Repeat all" in a music player? → **Circular Doubly Linked List**

**Example 4:** On the list 1→2→3→4→5, slow = 1 step, fast = 2 steps. Where is slow when fast is at the end? → **3** (the middle)
