---
title_gu: કંટ્રોલ સ્ટ્રક્ચર (Control Structures)
title_en: Control Structures
section: ta-programming
order: 2
marks_weight: 4
---

## આ શું છે?
- સામાન્ય રીતે કોડ **ઉપરથી નીચે એક-એક લાઇન** ચાલે. **કંટ્રોલ સ્ટ્રક્ચર (Control Structure)** આ ક્રમ **બદલે** છે.
- રોજનું ઉદાહરણ: "**જો** વરસાદ હોય **તો** છત્રી લો" = `if`. "**જ્યાં સુધી** ઘંટ ન વાગે ત્યાં સુધી ભણો" = `while`.
- ત્રણ પાયાના પ્રકાર (કોઈ પણ પ્રોગ્રામ આ 3 થી બને — **Structured Programming**): **ક્રમ (Sequence)**, **પસંદગી (Selection)**, **પુનરાવર્તન (Iteration)**.

## નિયમ
### 1. પસંદગી (Selection)

```c
if (marks >= 48)        printf("Pass");
else if (marks >= 40)   printf("Close");
else                    printf("Fail");
```

- **switch:** એક કિંમત પ્રમાણે ઘણા વિકલ્પ. **`break` ભૂલો તો નીચેના case પણ ચાલે = Fall-through.**
  - C / Java માં `switch` માં **int, char, enum** (Java 7+ માં String); **float નહીં**. બધા case અજોડ (unique) અને **constant** જોઈએ.
- **Ternary:** `max = (a > b) ? a : b;`

### 2. પુનરાવર્તન (Loops)

| | **for** | **while** | **do-while** |
|---|---|---|---|
| શરત ક્યારે | શરૂઆતમાં | શરૂઆતમાં | **અંતે** |
| નિયંત્રણ | **Entry-controlled** | **Entry-controlled** | **Exit-controlled** |
| ઓછામાં ઓછું | 0 વાર | 0 વાર | **1 વાર** |
| ક્યારે વાપરવું | ગણતરી ખબર હોય | ગણતરી ખબર ન હોય | મેનુ — એક વાર તો બતાવવું જ |

```c
for (int i = 0; i < 5; i++)  printf("%d ", i);  // 0 1 2 3 4
int j = 10;
do { printf("%d ", j); } while (j < 5);  // 10 (એક વાર)
```

### 3. કૂદકો (Jump)

| શબ્દ | કામ |
|---|---|
| **break** | લૂપ / switch **પૂરી રીતે બહાર** |
| **continue** | આ ફેરો છોડી **આગળના ફેરા**માં |
| **return** | ફંક્શનમાંથી બહાર |
| goto | સીધો કૂદકો — વાપરવું ટાળો (spaghetti code) |

- nested loop માં `break` ફક્ત **અંદરના** લૂપમાંથી બહાર લઈ જાય.

### 4. Nested loop ની ગણતરી

```c
for (int i = 1; i <= n; i++)
    for (int j = 1; j <= i; j++)
        printf("*");
```
- `*` ની સંખ્યા = 1 + 2 + … + n = **n(n + 1) / 2** → O(n²).

### 5. Short-circuit (અગત્યનું)
- `A && B` → A **ખોટું** હોય તો **B ચાલે જ નહીં**. `A || B` → A **સાચું** હોય તો B ચાલે જ નહીં.
- તેથી `if (p != NULL && p->x > 0)` સુરક્ષિત છે.

## ટ્રિક
- **"do-while = પહેલાં કરો, પછી પૂછો"** → ઓછામાં ઓછું 1 વાર.
- લૂપની ગણતરી: `for (i = a; i < b; i += c)` → **⌈(b − a) / c⌉** વાર. `<=` હોય તો ⌊(b − a) / c⌋ + 1.
- `for (;;)` અને `while (1)` = **અનંત લૂપ (Infinite loop)**.
- `if (x = 5)` ની ભૂલ: આ **અસાઇનમેન્ટ** છે → હંમેશા true (C માં). સરખામણી `==`.
- `for` પછી ભૂલથી `;` → લૂપનું શરીર **ખાલી**, નીચેની લાઇન એક જ વાર ચાલે.

## ઉદાહરણ
**ઉદાહરણ 1:** `for (i = 0; i < 10; i += 3)` કેટલી વાર ચાલશે?
- i = 0, 3, 6, 9 → **4 વાર** (⌈10/3⌉ = 4)

**ઉદાહરણ 2 (Fall-through):**
```c
int d = 2;
switch (d) {
  case 1: printf("A");
  case 2: printf("B");
  case 3: printf("C"); break;
  default: printf("D");
}
```
- case 2 થી શરૂ, break સુધી → **BC**

**ઉદાહરણ 3 (continue):** `for (i = 1; i <= 5; i++) { if (i == 3) continue; printf("%d", i); }` → **1245**

**ઉદાહરણ 4:** `int i = 5; while (i-- > 0) printf("%d", i);` → સરખામણી પછી ઘટે → **43210**

**ઉદાહરણ 5:** `x = 5; while (x < 5) { x++; }` અને `do { x++; } while (x < 5);` — અંતે x? → while: **5**, do-while: **6**
