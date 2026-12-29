---
title_en: Trees and Binary Search Trees
---

## What is it?
- **Tree** = a structure that spreads from top to bottom — a family tree, folders and files, the ranks in an office.
- **Root** = the topmost node · **Parent / Child** · **Leaf** = one with no child · **Edge** = the joining line. n nodes have **n − 1 edges**.
- **Binary Tree** = each node has **at most 2** children.
- **BST (Binary Search Tree)** = **smaller on the left, bigger on the right** — fast to search.

<svg viewBox="0 0 260 150" width="260" height="150" role="img" aria-label="BST: root 50; left 30 (20, 40); right 70 (60, 80)">
  <g stroke="currentColor"><line x1="130" y1="22" x2="70" y2="65"/><line x1="130" y1="22" x2="190" y2="65"/><line x1="70" y1="65" x2="35" y2="115"/><line x1="70" y1="65" x2="100" y2="115"/><line x1="190" y1="65" x2="160" y2="115"/><line x1="190" y1="65" x2="225" y2="115"/></g>
  <g fill="#d1fae5" stroke="#059669"><circle cx="130" cy="22" r="16"/><circle cx="70" cy="65" r="16"/><circle cx="190" cy="65" r="16"/><circle cx="35" cy="115" r="16"/><circle cx="100" cy="115" r="16"/><circle cx="160" cy="115" r="16"/><circle cx="225" cy="115" r="16"/></g>
  <g font-size="12" fill="#065f46" text-anchor="middle"><text x="130" y="26">50</text><text x="70" y="69">30</text><text x="190" y="69">70</text><text x="35" y="119">20</text><text x="100" y="119">40</text><text x="160" y="119">60</text><text x="225" y="119">80</text></g>
</svg>

## Rules
### 1. Formulas (Root is level 0, height counted in edges)

| What | Formula |
|---|---|
| Maximum nodes at level l | **2ˡ** |
| Maximum nodes in a tree of height h | **2ʰ⁺¹ − 1** |
| Minimum height for n nodes | **⌊log₂ n⌋** |
| **Number of leaves** | **nodes with 2 children + 1** (n₀ = n₂ + 1) |
| Different BSTs with n nodes | **Catalan = (2n)! ÷ ((n+1)! n!)** → 1, 2, 5, 14 |

### 2. Types of Binary Tree

| Type | Condition |
|---|---|
| **Full** | Every node has 0 or 2 children |
| **Complete** | All levels full except the last, and the last is filled **from the left** (Heap) |
| **Perfect** | All leaves at the same level |
| **Balanced** | Difference between left and right heights ≤ 1 |
| **Skewed** | Long on one side → like a linked list, O(n) |

### 3. Traversal (ways to visit) — asked most often

| Method | Order | The tree above |
|---|---|---|
| **Inorder** | Left – **Root** – Right | 20 30 40 **50** 60 70 80 |
| **Preorder** | **Root** – Left – Right | **50** 30 20 40 70 60 80 |
| **Postorder** | Left – Right – **Root** | 20 40 30 60 80 70 **50** |
| **Level-order** | Level by level (Queue) | 50 30 70 20 40 60 80 |

- **Inorder of a BST = ascending order.** · Preorder → to copy a tree · Postorder → to delete a tree, expressions.

### 4. BST operations

| | Average | Worst (Skewed) |
|---|---|---|
| Search, insert, delete | **O(log n)** | **O(n)** |

- **3 cases of Delete:** leaf → just remove · 1 child → move the child up · **2 children → replace with the Inorder successor** (the smallest on the right side).
- Smallest = **leftmost**; largest = **rightmost**.

### 5. Balanced trees

| Tree | Feature |
|---|---|
| **AVL** | Balance factor (left − right height) = **−1, 0, 1**; if more, **Rotation: LL, RR (one), LR, RL (two)** |
| **Red-Black** | Red and black nodes; Java `TreeMap` |
| **B-Tree / B+ Tree** | Many children; **database and file index**. In B+, data is only in the leaves and the leaves are linked |
| **Expression tree** | leaf = number, inside = operator |
| Trie | Word search (autocomplete) |

## Tricks
- To remember the names: **"When does the root come?"** Pre = before, In = in between, Post = after.
- **To build a tree you need Inorder + (Pre or Post).** Pre + Post alone do **not** give a unique tree.
- **First** of Preorder = root; **last** of Postorder = root. In Inorder, what is left of the root is the left tree.
- Putting sorted numbers into a BST → **Skewed** (bad) → AVL is needed.

## Examples
**Example 1:** 45, 25, 65, 15, 35 are inserted in a BST. Inorder? → ascending order → **15 25 35 45 65**

**Example 2:** Preorder: A B D E C F, Inorder: D B E A C F. Postorder?
- root A; left D B E (root B), right C F (root C) → left post: D E B · right: F C → **D E B F C A**

**Example 3:** Maximum nodes in a binary tree of height 3 (edges)? → 2⁴ − 1 = **15**

**Example 4:** 20 nodes have 2 children. How many leaves? → 20 + 1 = **21**

**Example 5:** How many different BSTs from 4 different values? → **14**
