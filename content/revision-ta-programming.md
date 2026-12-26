---
title_gu: પ્રોગ્રામિંગ અને ડેટા સ્ટ્રક્ચર્સ — છેલ્લી રિવિઝન
title_en: Programming & DS — Last-minute Revision
---

દરેક પ્રકરણના મુખ્ય મુદ્દા અને ટ્રિક, એક જ પાના પર. કંઈ યાદ ન આવે તો પ્રકરણનું શીર્ષક દબાવી આખું પાનું વાંચો.

### 1. [પ્રોગ્રામિંગના પાયા (Fundamentals)](/ta-programming/programming-fundamentals)

|  | **Compiler** | **Interpreter** |
|---|---|---|
| ભાષાંતર | **આખો પ્રોગ્રામ એકસાથે** | **એક-એક લાઇન** |
| ભૂલ | બધી ભૂલ એકસાથે બતાવે | પહેલી ભૂલે **અટકે** |
| ઝડપ | ચાલવામાં **ઝડપી** | **ધીમો** |
| આઉટપુટ | અલગ **object / exe** ફાઇલ | અલગ ફાઇલ નહીં |
| ઉદાહરણ | C, C++, Go, Rust | Python, JavaScript, PHP, Ruby |

- **"Compiler = કવિતા આખી વાંચે, Interpreter = ઇન્ટરપ્રિટર (દુભાષિયો) વાક્ય-વાક્ય બોલે".**
- **2 ની ઘાત ચકાસવા:** `(n & (n-1)) == 0` → n બેનો ઘાત. `n & 1` → 1 હોય તો એકી.
- `x ^ x = 0`, `x ^ 0 = x` → XOR થી "એક જ વાર આવતી સંખ્યા" મળે.
- C માં `printf("%d", 10 == 10)` → **1** (true = 1).

### 2. [કંટ્રોલ સ્ટ્રક્ચર (Control Structures)](/ta-programming/control-structures)

|  | **for** | **while** | **do-while** |
|---|---|---|---|
| શરત ક્યારે | શરૂઆતમાં | શરૂઆતમાં | **અંતે** |
| નિયંત્રણ | **Entry-controlled** | **Entry-controlled** | **Exit-controlled** |
| ઓછામાં ઓછું | 0 વાર | 0 વાર | **1 વાર** |
| ક્યારે વાપરવું | ગણતરી ખબર હોય | ગણતરી ખબર ન હોય | મેનુ — એક વાર તો બતાવવું જ |

- **"do-while = પહેલાં કરો, પછી પૂછો"** → ઓછામાં ઓછું 1 વાર.
- લૂપની ગણતરી: `for (i = a; i < b; i += c)` → **⌈(b − a) / c⌉** વાર. `<=` હોય તો ⌊(b − a) / c⌋ + 1.
- `for (;;)` અને `while (1)` = **અનંત લૂપ (Infinite loop)**.
- `if (x = 5)` ની ભૂલ: આ **અસાઇનમેન્ટ** છે → હંમેશા true (C માં). સરખામણી `==`.
- `for` પછી ભૂલથી `;` → લૂપનું શરીર **ખાલી**, નીચેની લાઇન એક જ વાર ચાલે.

### 3. [ફંક્શન અને મોડ્યુલર પ્રોગ્રામિંગ (Functions & Modular Programming)](/ta-programming/functions-modular)

|  | **Call by Value** | **Call by Reference** |
|---|---|---|
| શું મોકલાય | કિંમતની **નકલ** | **સરનામું** (address) |
| મૂળ ચલ | **બદલાય નહીં** | **બદલાય** |
| મેમરી | વધારે (નકલ) | ઓછી |
| ભાષા | **C (હંમેશા value)**, Java (value) | C++ `&`; C માં pointer થી અસર |

- **"Value = ઝેરોક્ષ, Reference = ઘરનું સરનામું".** ઝેરોક્ષ પર લખો તો અસલ ન બદલાય.
- **Coupling ઓછું, Cohesion વધુ** ("જોડાણ ઓછું, એકતા વધુ").
- Coincidental cohesion અને Content coupling = **સૌથી ખરાબ** (બંને "Co-Con").
- `static` ચલ **એક જ વાર** initialize થાય.

### 4. [એરે અને સ્ટ્રિંગ (Arrays & Strings)](/ta-programming/arrays-strings)

| ક્રિયા | Array | કેમ |
|---|---|---|
| **i મું તત્વ વાંચવું (Access)** | **O(1)** | સરનામું સીધું ગણાય |
| શોધવું (ગોઠવેલું નથી) | O(n) | દરેક જોવું |
| શોધવું (ગોઠવેલું) | O(log n) | Binary Search |
| **વચ્ચે ઉમેરવું / કાઢવું** | **O(n)** | બાકીનાં ખસેડવાં પડે |
| છેડે ઉમેરવું (Dynamic array) | O(1) amortized | ભરાય તો બમણું કરે |

- n મું તત્વ → index **n − 1**. `a[n]` = **Out of bounds** (C માં ચેતવણી નહીં!).
- **ઊલટાવવું (Reverse):** બે છેડેથી અદલાબદલી, **n/2** વાર.
- **Palindrome** (આગળ-પાછળ સરખું): `s == s[::-1]` (Python).
- 2-D સરનામામાં **"હાર પૂરી × કૉલમની સંખ્યા"** (Row-major).

### 5. [ઑબ્જેક્ટ ઓરિએન્ટેડ પ્રોગ્રામિંગ (OOP)](/ta-programming/oop)

|  | **Overloading** | **Overriding** |
|---|---|---|
| ક્યાં | **એક જ class** | **parent – child** |
| parameters | **જુદા** | **સરખા** |
| ક્યારે નક્કી | **Compile time** (Static / Early binding) | **Runtime** (Dynamic / Late binding) |
| C++ | — | `virtual` ફંક્શન |

- યાદ: **"A-P-I-E"** → Abstraction, Polymorphism, Inheritance, Encapsulation.
- **Abstraction = શું બતાવવું (design), Encapsulation = કેવી રીતે છુપાવવું (implementation).**
- "Over-**load** = **load** વધારો (parameters જુદા)", "Over-**ride** = ઉપર **સવાર** (parent ને બદલે)".
- Smalltalk = શુદ્ધ OOP · **Java 100% OOP નથી** (primitive int, char).

### 6. [ઍક્સેપ્શન હેન્ડલિંગ અને સારી કોડિંગ પદ્ધતિ](/ta-programming/exception-handling-best-practices)
- **try** = જોખમી કોડ · **catch / except** = ભૂલ પકડે; **નાનો (child) પહેલાં, મોટો (Exception) છેલ્લે** · **finally** = ભૂલ થાય કે ન થાય, **હંમેશા** ચાલે → ફાઇલ / કનેક્શન બંધ કરવા · **throw** = હાથે exception **ફેંકવું** · **throws** = method જાહેર કરે "મારાથી આ ભૂલ આવી શકે" (Java)
- **finally = "ભલે જે થાય"**. આઉટપુટના પ્રશ્નમાં finally નું લખાણ **હંમેશા** ઉમેરો.
- **throw = ફેંકો (એક વાર, અંદર)**, **throws = ચેતવણી (method ની સહીમાં)**.
- Catch નો ક્રમ: child → parent. ઊલટો લખો તો Java માં **compile error**.
- DRY નું ઊલટું = **WET** ("Write Everything Twice").

### 7. [રિકર્ઝન (Recursion)](/ta-programming/recursion)

| પ્રશ્ન | સૂત્ર | કૉલ / સમય |
|---|---|---|
| Factorial | n × f(n−1) | O(n) |
| **Fibonacci** | f(n−1) + f(n−2) | **O(2ⁿ)** (સીધું લખો તો) |
| **Tower of Hanoi** | 2 T(n−1) + 1 | **2ⁿ − 1** ચાલ |
| GCD (Euclid) | gcd(b, a % b) | O(log n) |
| Binary Search | અડધા ભાગમાં | O(log n) |
| Power xⁿ (ઝડપી) | (x^(n/2))² | O(log n) |

- આઉટપુટનો પ્રશ્ન: **print કૉલની પહેલાં કે પછી?** પહેલાં → આગળ જતાં છપાય (3 2 1). પછી → પાછા ફરતાં છપાય (1 2 3).
- **Hanoi:** 3 ડિસ્ક → 7, 4 → 15, 5 → 31, 10 → 1023 (2ⁿ − 1).
- Base case કઈ? → "સૌથી નાનો પ્રશ્ન જેનો જવાબ સીધો ખબર છે".

### 8. [સ્ટેક અને ક્યુ (Stack & Queue)](/ta-programming/stack-queue)
- **push** = ઉપર મૂકવું — ભરાયેલું હોય તો **Overflow** · **pop** = ઉપરથી કાઢવું — ખાલી હોય તો **Underflow** · **peek / top** = ઉપરનું જોવું, કાઢવું નહીં
- **Stack = થાળી, Queue = લાઇન.** DFS → Stack, BFS → Queue ("**B-Q**, **D-S**").
- **Infix → Postfix હાથે ઝડપથી:** બધા કૌંસ મૂકો → ઓપરેટરને તેના કૌંસના **બહાર જમણે** ખસેડો → કૌંસ કાઢો.
- **2 Stack થી Queue બને**, **2 Queue થી Stack બને**.
- push ક્રમ 1, 2, 3 હોય તો **3, 1, 2** pop ક્રમ **અશક્ય** (3 પછી 2 પહેલાં આવે).

### 9. [લિંક્ડ લિસ્ટ (Linked List)](/ta-programming/linked-list)

|  | Array | Linked List |
|---|---|---|
| મેમરી | અડીને (Contiguous) | વિખરાયેલી |
| **i મું તત્વ** | **O(1)** | **O(n)** |
| **શરૂઆતમાં ઉમેરવું** | O(n) | **O(1)** |
| વચ્ચે ઉમેરવું (સ્થાન ખબર) | O(n) | **O(1)** |
| વધારાની જગ્યા | નહીં | **pointer** ની |
| Binary Search | ✔ | ✗ (સીધો index નથી) |
| Cache | ઝડપી | ધીમું |

| ક્રિયા | Singly | Doubly |
|---|---|---|
| શરૂઆતમાં ઉમેરો | O(1) | O(1) |
| અંતે ઉમેરો (tail pointer હોય) | O(1) | O(1) |
| **છેલ્લું કાઢો** | **O(n)** (પહેલાનો શોધવો પડે) | **O(1)** |
| શોધો | O(n) | O(n) |

- નવો node જોડતી વખતે ક્રમ: **"પહેલાં નવાનો હાથ, પછી જૂનાનો"** — ઊલટું કરો તો બાકીની યાદી ખોવાય.
- **"વારંવાર વાંચવું → Array; વારંવાર ઉમેરવું-કાઢવું → Linked List".**
- Stack → Linked List માં **head** થી push/pop (O(1)).

### 10. [ટ્રી અને BST (Trees & Binary Search Tree)](/ta-programming/trees-bst)

| રીત | ક્રમ | ઉપરનું ટ્રી |
|---|---|---|
| **Inorder** | ડાબું – **મૂળ** – જમણું | 20 30 40 **50** 60 70 80 |
| **Preorder** | **મૂળ** – ડાબું – જમણું | **50** 30 20 40 70 60 80 |
| **Postorder** | ડાબું – જમણું – **મૂળ** | 20 40 30 60 80 70 **50** |
| **Level-order** | સ્તર પ્રમાણે (Queue) | 50 30 70 20 40 60 80 |

- નામ યાદ: **"મૂળ ક્યારે?"** Pre = પહેલાં, In = વચ્ચે, Post = પછી.
- **ટ્રી બનાવવા Inorder + (Pre કે Post) જોઈએ.** ફક્ત Pre + Post થી અજોડ ટ્રી **ન** બને.
- Preorder નો **પહેલો** = root; Postorder નો **છેલ્લો** = root. Inorder માં root ની ડાબે ડાબું ટ્રી.
- ગોઠવેલી સંખ્યાઓ BST માં નાખો → **Skewed** (ખરાબ) → AVL જોઈએ.

### 11. [હીપ અને ગ્રાફ (Heap & Graph)](/ta-programming/heap-graph)

|  | **BFS** (Breadth First) | **DFS** (Depth First) |
|---|---|---|
| રીત | સ્તર-સ્તર, પડોશી પહેલાં | એક રસ્તે ઊંડે, પછી પાછા |
| રચના | **Queue** | **Stack / Recursion** |
| ઉપયોગ | **ટૂંકો રસ્તો (weight વગર)**, મિત્રોના મિત્રો | ચક્ર શોધવું, Topological sort, ભુલભુલામણી |
| સમય | O(V + E) | O(V + E) |

- **Dijkstra** = એક જગ્યાથી ટૂંકો રસ્તો (**Shortest path**) — **ઋણ weight નહીં** · **Bellman-Ford** = ઋણ weight પણ ચાલે; ઋણ ચક્ર શોધે; O(VE) · **Floyd-Warshall** = **બધી જોડી** વચ્ચે; O(V³) · **Kruskal** = **MST** — નાની edge પહેલાં, ચક્ર ન બને તે લો (Union-Find) · **Prim** = MST — એક vertex થી વધતા જાઓ · **Topological sort** = DAG માં ક્રમ — કોર્સ, build order
- **B-Q-શોર્ટ, D-S-ઊંડું** (BFS-Queue, DFS-Stack).
- **"Dijkstra ને નેગેટિવ ન ગમે"** → Bellman-Ford.
- **MST:** Kruskal = **K**aapi (edge પસંદ), Prim = **P**oint થી.
- Heap ≠ BST: Heap માં ડાબે-જમણે ક્રમ નથી, ફક્ત ઉપર-નીચે.

### 12. [શોધ અને ગોઠવણી (Searching & Sorting)](/ta-programming/searching-sorting)

| Sort | શ્રેષ્ઠ | સરેરાશ | ખરાબ | જગ્યા | Stable? |
|---|---|---|---|---|---|
| **Bubble** | O(n)* | O(n²) | O(n²) | O(1) | ✔ |
| **Selection** | **O(n²)** | O(n²) | O(n²) | O(1) | ✗ |
| **Insertion** | **O(n)** | O(n²) | O(n²) | O(1) | ✔ |
| **Merge** | O(n log n) | O(n log n) | **O(n log n)** | **O(n)** | ✔ |
| **Quick** | O(n log n) | O(n log n) | **O(n²)** | O(log n) | ✗ |
| **Heap** | O(n log n) | O(n log n) | O(n log n) | O(1) | ✗ |
| Counting | O(n + k) | O(n + k) | O(n + k) | O(k) | ✔ |
| Radix | O(nk) | O(nk) | O(nk) | O(n + k) | ✔ |

- **"M-H હંમેશા n log n"** (Merge, Heap) · **"Quick ઝડપી, પણ ખરાબ દિવસે n²"**.
- **Selection હંમેશા n²** — ગોઠવેલું હોય તો પણ.
- Bubble પાસ **k** પછી → છેલ્લા **k** મોટા પોતાની જગ્યાએ.
- Stable યાદ: **"MIB + CR"** (Merge, Insertion, Bubble, Counting, Radix).

### 13. [હૅશિંગ (Hashing)](/ta-programming/hashing)
- **Division** = `key % m` — m **અવિભાજ્ય (Prime)** હોય તો સારું · **Mid-square** = key² ના વચ્ચેના અંક · **Folding** = અંકોના ટુકડા કરી સરવાળો: 123456 → 12 + 34 + 56 = 102 · **Multiplication** = m × (key × A નો દશાંશ ભાગ)
- ગણતરીમાં: દરેક key માટે `key % m` લખો, ખાનું ભરેલું → **આગળ એક-એક** જાઓ (છેડે પહોંચો તો 0 થી).
- **Chaining = બહાર લટકાવો, Probing = અંદર જગ્યા શોધો.**
- α > 1 ફક્ત **chaining** માં શક્ય.

### 14. [સમય અને જગ્યા (Time & Space Complexity, Big-O)](/ta-programming/complexity)
- **O (Big-O)** = ઉપલી મર્યાદા — "આનાથી વધુ ધીમું નહીં" · **Ω (Omega)** = નીચલી મર્યાદા — "આનાથી ઝડપી નહીં" · **Θ (Theta)** = બંને સરખી — **ચોક્કસ** વૃદ્ધિ
- લૂપ: `i++` → n · `i *= 2` અથવા `i /= 2` → log n · બે nested → n² · nested પણ `j <= i` → n²/2 → O(n²).
- `for (i = 1; i*i <= n; i++)` → **O(√n)**.
- **2¹⁰ ≈ 1000, 2²⁰ ≈ 10 લાખ, 2³⁰ ≈ 100 કરોડ** → log₂ તરત.
- "Best case જોઈએ" પૂછે → O નહીં, કિસ્સો જુઓ (Insertion → O(n)).

### 15. [ડાયનેમિક પ્રોગ્રામિંગ (Dynamic Programming)](/ta-programming/dynamic-programming)

|  | **Memoization (Top-down)** | **Tabulation (Bottom-up)** |
|---|---|---|
| શરૂઆત | મોટા પ્રશ્નથી, recursion | નાનાથી, loop |
| ક્યાં સાચવે | જરૂર પડે ત્યારે (map / array) | આખું **ટેબલ** ભરે |
| Stack | વપરાય (overflow શક્ય) | નહીં |
| ક્યારે સારું | બધા નાના પ્રશ્ન જરૂરી ન હોય | બધા જોઈએ |

- પ્રશ્નમાં "**minimum / maximum / કેટલી રીતે**" + ફરી આવતા નાના પ્રશ્ન → **DP**.
- **Fractional knapsack → Greedy; 0/1 knapsack → DP.** (અપૂર્ણાંક લઈ શકાય તો લોભી ચાલે.)
- **"Memo = યાદદાસ્ત નોંધ (ઉપરથી), Table = કોષ્ટક (નીચેથી)".**

### 16. [ડિઝાઇન પેટર્ન (Design Patterns)](/ta-programming/design-patterns)

| પ્રકાર | શેના માટે | ઉદાહરણ |
|---|---|---|
| **Creational** (5) | object **બનાવવાની** રીત | **Singleton, Factory Method, Abstract Factory**, Builder, Prototype |
| **Structural** (7) | class-object **જોડવાની** રીત | Adapter, Decorator, Facade, Proxy, Composite, Bridge, Flyweight |
| **Behavioral** (11) | object વચ્ચે **વાતચીત** | Observer, Strategy, Iterator, Command, State, Template Method … |

- **S = Single (એક જ)**, **F = Factory (ફેક્ટરી બનાવે)**, **O = Observe (જોઈ રહ્યા છે → Notify)**.
- પ્રશ્નમાં "**private constructor**" → Singleton. "**new શબ્દ છુપાવવો**" → Factory. "**subscribe / notify**" → Observer.
- 5 + 7 + 11 = **23**.

### 17. [કોડ ટ્રેસિંગ — આઉટપુટ શોધો (Code Tracing)](/ta-programming/code-tracing)

| કોડ | C / C++ | Java | Python | JavaScript |
|---|---|---|---|---|
| `7 / 2` | 3 | 3 | **3.5** | 3.5 |
| `-7 / 2` | −3 | −3 | −3.5 (`//` → **−4**) | −3.5 |
| `-7 % 3` | −1 | −1 | **2** | −1 |
| `"5" + 3` | pointer | "53" | **ભૂલ (TypeError)** | "53" |
| `"5" - 3` | — | ભૂલ | ભૂલ | **2** |
| `0.1 + 0.2 == 0.3` | false | false | **False** | false |

- **`i++` ને અલગ લાઇનમાં લખો:** post → પહેલાં વાપરો, પછી વધારો.
- **લૂપ પૂરો થયા પછી i ની કિંમત** પૂછે છે: `for (i = 0; i < 5; i++);` → i = **5** (4 નહીં).
- `switch` માં `break` શોધો; ન હોય તો નીચે સરકો.
- `static` ચલ ફક્ત **પહેલી વાર** initialize.
- Recursion: print **કૉલ પહેલાં** કે **પછી**?
