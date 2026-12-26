---
title_gu: રિકર્ઝન (Recursion)
title_en: Recursion
section: ta-programming
order: 7
marks_weight: 4
---

## આ શું છે?
- **રિકર્ઝન (Recursion)** = ફંક્શન **પોતાને જ** ફરી બોલાવે, દર વખતે **નાનો** પ્રશ્ન લઈને.
- ઉદાહરણ: લાઇનમાં ઊભા છો, "હું કેટલામો?" → આગળવાળાને પૂછો → તે તેના આગળવાળાને … → પહેલો કહે "હું 1" → જવાબ પાછો આવે, દરેક +1 કરે.
- **Base case (અટકવાની શરત)** = પહેલો માણસ "હું 1". **Recursive case** = આગળવાળાને પૂછવું.

## નિયમ
### 1. બે ભાગ ફરજિયાત

```c
int fact(int n) {
    if (n <= 1) return 1;  // Base case
    return n * fact(n - 1);  // Recursive case — દર વખતે n નાનો
}
```
- **Base case ન હોય** કે n નાનો ન થાય → અનંત કૉલ → **Stack Overflow**.
- દરેક કૉલ **Call stack** માં નવો ખાનો (**Stack frame / Activation record**: parameters, local ચલ, પાછા ફરવાનું સરનામું) રોકે → જગ્યા **O(ઊંડાઈ)**.

**fact(3) ની સફર:** fact(3) → 3 × fact(2) → 2 × fact(1) → 1 → પાછા: 2 → **6**

### 2. પ્રખ્યાત રિકર્ઝન

| પ્રશ્ન | સૂત્ર | કૉલ / સમય |
|---|---|---|
| Factorial | n × f(n−1) | O(n) |
| **Fibonacci** | f(n−1) + f(n−2) | **O(2ⁿ)** (સીધું લખો તો) |
| **Tower of Hanoi** | 2 T(n−1) + 1 | **2ⁿ − 1** ચાલ |
| GCD (Euclid) | gcd(b, a % b) | O(log n) |
| Binary Search | અડધા ભાગમાં | O(log n) |
| Power xⁿ (ઝડપી) | (x^(n/2))² | O(log n) |

### 3. પ્રકાર
- **Direct** (પોતાને) · **Indirect** (A → B → A) · **Linear** (એક કૉલ) · **Tree / Binary** (બે કૉલ, Fibonacci) · **Tail recursion** (કૉલ **છેલ્લું** કામ; compiler લૂપમાં ફેરવી શકે).

### 4. Recursion vs Iteration

| | Recursion | Iteration (loop) |
|---|---|---|
| કોડ | ટૂંકો, સ્પષ્ટ | લાંબો |
| મેમરી | **વધુ** (stack) | ઓછી |
| ઝડપ | થોડું ધીમું | ઝડપી |
| ક્યાં સારું | Tree, Graph, Divide & Conquer | સાદી ગણતરી |

- દરેક recursion ને **stack** વાપરી loop માં ફેરવી શકાય.

## ટ્રિક
- આઉટપુટનો પ્રશ્ન: **print કૉલની પહેલાં કે પછી?** પહેલાં → આગળ જતાં છપાય (3 2 1). પછી → પાછા ફરતાં છપાય (1 2 3).
- **Hanoi:** 3 ડિસ્ક → 7, 4 → 15, 5 → 31, 10 → 1023 (2ⁿ − 1).
- Base case કઈ? → "સૌથી નાનો પ્રશ્ન જેનો જવાબ સીધો ખબર છે".

## ઉદાહરણ
**ઉદાહરણ 1:**
```c
void p(int n) { if (n == 0) return; printf("%d ", n); p(n - 1); printf("%d ", n); }
p(3);
```
- જતાં 3 2 1, પાછા ફરતાં 1 2 3 → **3 2 1 1 2 3**

**ઉદાહરણ 2:** `int f(int n) { if (n < 10) return n; return n % 10 + f(n / 10); }` → f(2468)?
- અંકોનો સરવાળો: 8 + 6 + 4 + 2 = **20**

**ઉદાહરણ 3:** `f(n) = f(n−1) + f(n−2)`, f(0) = 0, f(1) = 1 → f(7)?
- 0, 1, 1, 2, 3, 5, 8, 13 → **13**

**ઉદાહરણ 4:** 6 ડિસ્ક ના Tower of Hanoi માં ઓછામાં ઓછી ચાલ? → 2⁶ − 1 = **63**
