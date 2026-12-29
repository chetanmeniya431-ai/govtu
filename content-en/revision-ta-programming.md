---
title_en: Programming & DS — Last-minute Revision
---

The main points and tricks of every chapter on one page. If you cannot recall something, press the chapter title and read the full page.

### 1. [Programming Fundamentals](/ta-programming/programming-fundamentals)

|  | **Compiler** | **Interpreter** |
|---|---|---|
| Translation | **Whole program at once** | **Line by line** |
| Errors | Shows all errors together | **Stops** at the first error |
| Speed | **Fast** to run | **Slow** |
| Output | A separate **object / exe** file | No separate file |
| Examples | C, C++, Go, Rust | Python, JavaScript, PHP, Ruby |

- **"A Compiler reads the whole poem, an Interpreter speaks sentence by sentence".**
- **To check a power of 2:** `(n & (n-1)) == 0` → n is a power of two. `n & 1` → odd if 1.
- `x ^ x = 0`, `x ^ 0 = x` → XOR finds "the number that comes only once".
- In C `printf("%d", 10 == 10)` → **1** (true = 1).

### 2. [Control Structures](/ta-programming/control-structures)

|  | **for** | **while** | **do-while** |
|---|---|---|---|
| When is the condition checked | At the start | At the start | **At the end** |
| Control | **Entry-controlled** | **Entry-controlled** | **Exit-controlled** |
| At least | 0 times | 0 times | **1 time** |
| When to use | Count is known | Count is not known | Menu — must show at least once |

- **"do-while = do first, ask later"** → at least 1 time.
- Loop count: `for (i = a; i < b; i += c)` → **⌈(b − a) / c⌉** times. With `<=` it is ⌊(b − a) / c⌋ + 1.
- `for (;;)` and `while (1)` = **Infinite loop**.
- The mistake `if (x = 5)`: this is an **assignment** → always true (in C). Comparison is `==`.
- `;` after `for` by mistake → the loop body is **empty**, the line below runs only once.

### 3. [Functions & Modular Programming](/ta-programming/functions-modular)

|  | **Call by Value** | **Call by Reference** |
|---|---|---|
| What is sent | A **copy** of the value | The **address** |
| Original variable | **Does not change** | **Changes** |
| Memory | More (copy) | Less |
| Language | **C (always value)**, Java (value) | C++ `&`; in C the effect by pointer |

- **"Value = photocopy, Reference = house address".** Writing on a photocopy does not change the original.
- **Low Coupling, high Cohesion** ("less joining, more unity").
- Coincidental cohesion and Content coupling = the **worst** (both "Co-Con").
- A `static` variable is initialised **only once**.

### 4. [Arrays & Strings](/ta-programming/arrays-strings)

| Operation | Array | Why |
|---|---|---|
| **Read the i-th element (Access)** | **O(1)** | The address is calculated directly |
| Search (not sorted) | O(n) | Look at each |
| Search (sorted) | O(log n) | Binary Search |
| **Insert / delete in the middle** | **O(n)** | The rest must be moved |
| Add at the end (Dynamic array) | O(1) amortized | Doubles when full |

- n-th element → index **n − 1**. `a[n]` = **Out of bounds** (no warning in C!).
- **Reverse:** swap from both ends, **n/2** times.
- **Palindrome** (same forwards and backwards): `s == s[::-1]` (Python).
- In a 2-D address: **"rows completed × number of columns"** (Row-major).

### 5. [Object Oriented Programming (OOP)](/ta-programming/oop)

|  | **Overloading** | **Overriding** |
|---|---|---|
| Where | **The same class** | **parent – child** |
| parameters | **Different** | **The same** |
| When decided | **Compile time** (Static / Early binding) | **Runtime** (Dynamic / Late binding) |
| C++ | — | `virtual` function |

- Remember: **"A-P-I-E"** → Abstraction, Polymorphism, Inheritance, Encapsulation.
- **Abstraction = what to show (design), Encapsulation = how to hide (implementation).**
- "Over-**load** = more **load** (different parameters)", "Over-**ride** = **ride** on top (replaces the parent)".
- Smalltalk = pure OOP · **Java is not 100% OOP** (primitive int, char).

### 6. [Exception handling and good coding practice](/ta-programming/exception-handling-best-practices)
- **try** = risky code · **catch / except** = catches the error; **small (child) first, big (Exception) last** · **finally** = runs **always**, error or not → to close a file / connection · **throw** = to **throw** an exception by hand · **throws** = a method declares "this error may come from me" (Java)
- **finally = "whatever happens"**. In output questions **always** add the text of finally.
- **throw = throw (one, inside)**, **throws = warning (in the method signature)**.
- Order of catch: child → parent. The reverse gives a **compile error** in Java.
- Opposite of DRY = **WET** ("Write Everything Twice").

### 7. [Recursion](/ta-programming/recursion)

| Problem | Formula | Calls / time |
|---|---|---|
| Factorial | n × f(n−1) | O(n) |
| **Fibonacci** | f(n−1) + f(n−2) | **O(2ⁿ)** (if written directly) |
| **Tower of Hanoi** | 2 T(n−1) + 1 | **2ⁿ − 1** moves |
| GCD (Euclid) | gcd(b, a % b) | O(log n) |
| Binary Search | In half | O(log n) |
| Power xⁿ (fast) | (x^(n/2))² | O(log n) |

- Output question: **is print before or after the call?** Before → prints while going forward (3 2 1). After → prints while coming back (1 2 3).
- **Hanoi:** 3 discs → 7, 4 → 15, 5 → 31, 10 → 1023 (2ⁿ − 1).
- Which base case? → "the smallest problem whose answer is known directly".

### 8. [Stack & Queue](/ta-programming/stack-queue)
- **push** = put on top — if full, **Overflow** · **pop** = take from the top — if empty, **Underflow** · **peek / top** = see the top, do not take it out
- **Stack = plates, Queue = line.** DFS → Stack, BFS → Queue ("**B-Q**, **D-S**").
- **Infix → Postfix quickly by hand:** put all brackets → move each operator **outside to the right** of its bracket → remove brackets.
- **2 Stacks make a Queue**, **2 Queues make a Stack**.
- If the push order is 1, 2, 3, the pop order **3, 1, 2** is **impossible** (after 3, 2 comes first).

### 9. [Linked List](/ta-programming/linked-list)

|  | Array | Linked List |
|---|---|---|
| Memory | Side by side (Contiguous) | Scattered |
| **i-th element** | **O(1)** | **O(n)** |
| **Insert at the start** | O(n) | **O(1)** |
| Insert in the middle (place known) | O(n) | **O(1)** |
| Extra space | No | For the **pointer** |
| Binary Search | ✔ | ✗ (no direct index) |
| Cache | Fast | Slow |

| Operation | Singly | Doubly |
|---|---|---|
| Insert at the start | O(1) | O(1) |
| Insert at the end (with a tail pointer) | O(1) | O(1) |
| **Remove the last** | **O(n)** (must find the one before) | **O(1)** |
| Search | O(n) | O(n) |

- Order for joining a new node: **"first the new one's hand, then the old one's"** — the reverse loses the rest of the list.
- **"Read often → Array; insert and delete often → Linked List".**
- Stack → push/pop from the **head** of a Linked List (O(1)).

### 10. [Trees & Binary Search Tree](/ta-programming/trees-bst)

| Method | Order | The tree above |
|---|---|---|
| **Inorder** | left – **root** – right | 20 30 40 **50** 60 70 80 |
| **Preorder** | **root** – left – right | **50** 30 20 40 70 60 80 |
| **Postorder** | left – right – **root** | 20 40 30 60 80 70 **50** |
| **Level-order** | By level (Queue) | 50 30 70 20 40 60 80 |

- Remember the name: **"when is the root?"** Pre = first, In = middle, Post = after.
- **To build a tree you need Inorder + (Pre or Post).** Only Pre + Post does **not** give a unique tree.
- The **first** of Preorder = root; the **last** of Postorder = root. In Inorder the left tree is left of the root.
- Put sorted numbers in a BST → **Skewed** (bad) → AVL is needed.

### 11. [Heap & Graph](/ta-programming/heap-graph)

|  | **BFS** (Breadth First) | **DFS** (Depth First) |
|---|---|---|
| Method | Level by level, neighbours first | Deep on one path, then back |
| Structure | **Queue** | **Stack / Recursion** |
| Uses | **Shortest path (without weight)**, friends of friends | Finding a cycle, Topological sort, maze |
| Time | O(V + E) | O(V + E) |

- **Dijkstra** = **Shortest path** from one place — **no negative weight** · **Bellman-Ford** = works with negative weight; finds a negative cycle; O(VE) · **Floyd-Warshall** = between **all pairs**; O(V³) · **Kruskal** = **MST** — smallest edge first, take it if no cycle (Union-Find) · **Prim** = MST — grow from one vertex · **Topological sort** = order in a DAG — courses, build order
- **B-Q-short, D-S-deep** (BFS-Queue, DFS-Stack).
- **"Dijkstra does not like negatives"** → Bellman-Ford.
- **MST:** Kruskal = picks **edges**, Prim = from a **P**oint.
- Heap ≠ BST: a Heap has no left-right order, only top-bottom.

### 12. [Searching & Sorting](/ta-programming/searching-sorting)

| Sort | Best | Average | Worst | Space | Stable? |
|---|---|---|---|---|---|
| **Bubble** | O(n)* | O(n²) | O(n²) | O(1) | ✔ |
| **Selection** | **O(n²)** | O(n²) | O(n²) | O(1) | ✗ |
| **Insertion** | **O(n)** | O(n²) | O(n²) | O(1) | ✔ |
| **Merge** | O(n log n) | O(n log n) | **O(n log n)** | **O(n)** | ✔ |
| **Quick** | O(n log n) | O(n log n) | **O(n²)** | O(log n) | ✗ |
| **Heap** | O(n log n) | O(n log n) | O(n log n) | O(1) | ✗ |
| Counting | O(n + k) | O(n + k) | O(n + k) | O(k) | ✔ |
| Radix | O(nk) | O(nk) | O(nk) | O(n + k) | ✔ |

- **"M-H always n log n"** (Merge, Heap) · **"Quick is fast, but n² on a bad day"**.
- **Selection is always n²** — even if already sorted.
- After **k** Bubble passes → the last **k** largest are in place.
- Remember Stable: **"MIB + CR"** (Merge, Insertion, Bubble, Counting, Radix).

### 13. [Hashing](/ta-programming/hashing)
- **Division** = `key % m` — good if m is **Prime** · **Mid-square** = middle digits of key² · **Folding** = cut the digits and add: 123456 → 12 + 34 + 56 = 102 · **Multiplication** = m × (decimal part of key × A)
- In calculation: write `key % m` for each key; slot full → go **forward one by one** (at the end start from 0).
- **Chaining = hang outside, Probing = find a place inside.**
- α > 1 is possible only in **chaining**.

### 14. [Time & Space Complexity (Big-O)](/ta-programming/complexity)
- **O (Big-O)** = upper limit — "not slower than this" · **Ω (Omega)** = lower limit — "not faster than this" · **Θ (Theta)** = both the same — **exact** growth
- Loop: `i++` → n · `i *= 2` or `i /= 2` → log n · two nested → n² · nested but `j <= i` → n²/2 → O(n²).
- `for (i = 1; i*i <= n; i++)` → **O(√n)**.
- **2¹⁰ ≈ 1000, 2²⁰ ≈ 10 lakh, 2³⁰ ≈ 100 crore** → log₂ at once.
- If it asks for the "Best case" → do not think of O, look at the case (Insertion → O(n)).

### 15. [Dynamic Programming](/ta-programming/dynamic-programming)

|  | **Memoization (Top-down)** | **Tabulation (Bottom-up)** |
|---|---|---|
| Start | From the big problem, recursion | From the small, loop |
| Where it saves | When needed (map / array) | Fills the whole **table** |
| Stack | Used (overflow possible) | No |
| When good | Not all small problems are needed | All are needed |

- "**minimum / maximum / in how many ways**" in the question + small problems that repeat → **DP**.
- **Fractional knapsack → Greedy; 0/1 knapsack → DP.** (If a fraction can be taken, greedy works.)
- **"Memo = memory note (from the top), Table = table (from the bottom)".**

### 16. [Design Patterns](/ta-programming/design-patterns)

| Type | For what | Examples |
|---|---|---|
| **Creational** (5) | Ways to **make** an object | **Singleton, Factory Method, Abstract Factory**, Builder, Prototype |
| **Structural** (7) | Ways to **join** classes and objects | Adapter, Decorator, Facade, Proxy, Composite, Bridge, Flyweight |
| **Behavioral** (11) | **Talk** between objects | Observer, Strategy, Iterator, Command, State, Template Method … |

- **S = Single (only one)**, **F = Factory (a factory makes it)**, **O = Observe (they are watching → Notify)**.
- In the question "**private constructor**" → Singleton. "**hide the word new**" → Factory. "**subscribe / notify**" → Observer.
- 5 + 7 + 11 = **23**.

### 17. [Code Tracing — find the output](/ta-programming/code-tracing)

| Code | C / C++ | Java | Python | JavaScript |
|---|---|---|---|---|
| `7 / 2` | 3 | 3 | **3.5** | 3.5 |
| `-7 / 2` | −3 | −3 | −3.5 (`//` → **−4**) | −3.5 |
| `-7 % 3` | −1 | −1 | **2** | −1 |
| `"5" + 3` | pointer | "53" | **Error (TypeError)** | "53" |
| `"5" - 3` | — | Error | Error | **2** |
| `0.1 + 0.2 == 0.3` | false | false | **False** | false |

- **Write `i++` on a separate line:** post → use first, then increase.
- The **value of i after the loop ends** is asked: `for (i = 0; i < 5; i++);` → i = **5** (not 4).
- Look for `break` in `switch`; if absent, slide down.
- A `static` variable is initialised only the **first time**.
- Recursion: is print **before** or **after** the call?
