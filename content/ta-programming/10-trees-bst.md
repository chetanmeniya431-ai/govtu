---
title_gu: ટ્રી અને BST (Trees & Binary Search Tree)
title_en: Trees and Binary Search Trees
section: ta-programming
order: 10
marks_weight: 5
---

## આ શું છે?
- **Tree (ટ્રી)** = ઉપરથી નીચે ફેલાતી રચના — કુટુંબનું આંબું, ફોલ્ડર-ફાઇલ, કચેરીનો હોદ્દાક્રમ.
- **Root** = સૌથી ઉપરનો node · **Parent / Child** · **Leaf** = જેને બાળક નથી · **Edge** = જોડતી લીટી. n node માં **n − 1 edge**.
- **Binary Tree** = દરેક node ને **વધુમાં વધુ 2** બાળક.
- **BST (Binary Search Tree)** = **ડાબે નાનાં, જમણે મોટાં** — શોધવું ઝડપી.

<svg viewBox="0 0 260 150" width="260" height="150" role="img" aria-label="BST: મૂળ 50; ડાબે 30 (20, 40); જમણે 70 (60, 80)">
  <g stroke="currentColor"><line x1="130" y1="22" x2="70" y2="65"/><line x1="130" y1="22" x2="190" y2="65"/><line x1="70" y1="65" x2="35" y2="115"/><line x1="70" y1="65" x2="100" y2="115"/><line x1="190" y1="65" x2="160" y2="115"/><line x1="190" y1="65" x2="225" y2="115"/></g>
  <g fill="#d1fae5" stroke="#059669"><circle cx="130" cy="22" r="16"/><circle cx="70" cy="65" r="16"/><circle cx="190" cy="65" r="16"/><circle cx="35" cy="115" r="16"/><circle cx="100" cy="115" r="16"/><circle cx="160" cy="115" r="16"/><circle cx="225" cy="115" r="16"/></g>
  <g font-size="12" fill="#065f46" text-anchor="middle"><text x="130" y="26">50</text><text x="70" y="69">30</text><text x="190" y="69">70</text><text x="35" y="119">20</text><text x="100" y="119">40</text><text x="160" y="119">60</text><text x="225" y="119">80</text></g>
</svg>

## નિયમ
### 1. સૂત્રો (Root ને level 0, height = edges માં)

| શું | સૂત્ર |
|---|---|
| level l પર મહત્તમ node | **2ˡ** |
| height h ના ટ્રીમાં મહત્તમ node | **2ʰ⁺¹ − 1** |
| n node ની ઓછામાં ઓછી height | **⌊log₂ n⌋** |
| **Leaf ની સંખ્યા** | **2 બાળકવાળા node + 1** (n₀ = n₂ + 1) |
| n node ના જુદા BST | **Catalan = (2n)! ÷ ((n+1)! n!)** → 1, 2, 5, 14 |

### 2. Binary Tree ના પ્રકાર

| પ્રકાર | શરત |
|---|---|
| **Full** | દરેક node ને 0 કે 2 બાળક |
| **Complete** | છેલ્લા સ્તર સિવાય બધાં ભરેલાં, છેલ્લું **ડાબેથી** ભરેલું (Heap) |
| **Perfect** | બધા leaf એક જ સ્તરે |
| **Balanced** | ડાબી-જમણી ઊંચાઈનો ફરક ≤ 1 |
| **Skewed** | એક જ બાજુ લાંબી → linked list જેવું, O(n) |

### 3. Traversal (ફરવાની રીત) — સૌથી વધુ પૂછાય

| રીત | ક્રમ | ઉપરનું ટ્રી |
|---|---|---|
| **Inorder** | ડાબું – **મૂળ** – જમણું | 20 30 40 **50** 60 70 80 |
| **Preorder** | **મૂળ** – ડાબું – જમણું | **50** 30 20 40 70 60 80 |
| **Postorder** | ડાબું – જમણું – **મૂળ** | 20 40 30 60 80 70 **50** |
| **Level-order** | સ્તર પ્રમાણે (Queue) | 50 30 70 20 40 60 80 |

- **BST નું Inorder = ચડતો ક્રમ.** · Preorder → ટ્રીની નકલ · Postorder → ટ્રી કાઢવા, expression.

### 4. BST ની ક્રિયાઓ

| | સરેરાશ | સૌથી ખરાબ (Skewed) |
|---|---|---|
| શોધ, ઉમેરો, કાઢો | **O(log n)** | **O(n)** |

- **Delete ના 3 કિસ્સા:** leaf → સીધું કાઢો · 1 બાળક → બાળકને ઉપર · **2 બાળક → Inorder successor** (જમણી બાજુનું સૌથી નાનું) થી બદલો.
- સૌથી નાનું = સૌથી **ડાબે**; સૌથી મોટું = સૌથી **જમણે**.

### 5. Balanced ટ્રી

| ટ્રી | ખાસિયત |
|---|---|
| **AVL** | Balance factor (ડાબી − જમણી ઊંચાઈ) = **−1, 0, 1**; વધે તો **Rotation: LL, RR (એક), LR, RL (બે)** |
| **Red-Black** | લાલ-કાળા node; Java `TreeMap` |
| **B-Tree / B+ Tree** | ઘણા બાળક; **ડેટાબેઝ અને ફાઇલ index**. B+ માં ડેટા ફક્ત leaf માં અને leaf જોડાયેલા |
| **Expression tree** | leaf = સંખ્યા, અંદર = ઓપરેટર |
| Trie | શબ્દ શોધ (autocomplete) |

## ટ્રિક
- નામ યાદ: **"મૂળ ક્યારે?"** Pre = પહેલાં, In = વચ્ચે, Post = પછી.
- **ટ્રી બનાવવા Inorder + (Pre કે Post) જોઈએ.** ફક્ત Pre + Post થી અજોડ ટ્રી **ન** બને.
- Preorder નો **પહેલો** = root; Postorder નો **છેલ્લો** = root. Inorder માં root ની ડાબે ડાબું ટ્રી.
- ગોઠવેલી સંખ્યાઓ BST માં નાખો → **Skewed** (ખરાબ) → AVL જોઈએ.

## ઉદાહરણ
**ઉદાહરણ 1:** BST માં 45, 25, 65, 15, 35 નાખ્યા. Inorder? → ચડતો ક્રમ → **15 25 35 45 65**

**ઉદાહરણ 2:** Preorder: A B D E C F, Inorder: D B E A C F. Postorder?
- root A; ડાબે D B E (root B), જમણે C F (root C) → ડાબું post: D E B · જમણું: F C → **D E B F C A**

**ઉદાહરણ 3:** height 3 (edges) ના binary tree માં મહત્તમ node? → 2⁴ − 1 = **15**

**ઉદાહરણ 4:** 20 node માં 2 બાળકવાળા, તો leaf? → 20 + 1 = **21**

**ઉદાહરણ 5:** 4 જુદી કિંમતોથી કેટલા જુદા BST? → **14**
