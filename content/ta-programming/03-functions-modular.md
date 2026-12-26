---
title_gu: ફંક્શન અને મોડ્યુલર પ્રોગ્રામિંગ (Functions & Modular Programming)
title_en: Functions and Modular Programming
section: ta-programming
order: 3
marks_weight: 4
---

## આ શું છે?
- **ફંક્શન (Function)** = નામવાળો કોડનો ટુકડો જે **એક કામ** કરે. મિક્સર જેવું: ફળ નાખો (**input / parameter**), રસ મળે (**output / return**).
- **મોડ્યુલર પ્રોગ્રામિંગ (Modular Programming)** = મોટા પ્રોગ્રામને **નાના સ્વતંત્ર ભાગ (Modules)** માં વહેંચવો — જેમ મકાન રૂમ-રૂમ બને.
- ફાયદા: **ફરી વાપરી શકાય (Reusability)**, સમજવું સહેલું, અલગ-અલગ ચકાસી શકાય, ટીમમાં વહેંચી શકાય, જાળવવું સહેલું (Maintainability).

## નિયમ
### 1. ફંક્શનના ભાગ

```c
int add(int a, int b);  // Declaration (Prototype)
int add(int a, int b) {  // Definition; a, b = Formal parameters
    return a + b;
}
int s = add(3, 4);  // Call; 3, 4 = Actual parameters (Arguments)
```

### 2. Call by Value vs Call by Reference (ખાસ પૂછાય)

| | **Call by Value** | **Call by Reference** |
|---|---|---|
| શું મોકલાય | કિંમતની **નકલ** | **સરનામું** (address) |
| મૂળ ચલ | **બદલાય નહીં** | **બદલાય** |
| મેમરી | વધારે (નકલ) | ઓછી |
| ભાષા | **C (હંમેશા value)**, Java (value) | C++ `&`; C માં pointer થી અસર |

```c
void swap(int *x, int *y) { int t = *x; *x = *y; *y = t; }
swap(&a, &b);  // હવે a અને b ખરેખર બદલાય
```
- Java માં object નો **reference પોતે value તરીકે** જાય → અંદરની કિંમત બદલી શકાય, પણ object જ બદલી ન શકાય.
- **Python = "Call by object reference"**: list બદલાય (mutable), int / string ન બદલાય (immutable).

### 3. Scope અને Lifetime

| પ્રકાર | ક્યાં દેખાય (Scope) | ક્યાં સુધી જીવે |
|---|---|---|
| **Local** | તે ફંક્શન / બ્લૉકમાં | ફંક્શન પૂરું થાય ત્યાં સુધી |
| **Global** | આખા પ્રોગ્રામમાં | આખો પ્રોગ્રામ |
| **static (local)** | ફંક્શનમાં | **આખો પ્રોગ્રામ** — કિંમત યાદ રહે |

**C ના Storage classes:** `auto` (default), `register` (CPU register), `static`, `extern` (બીજી ફાઇલનો ચલ).
- `static` અને global ની શરૂઆતની કિંમત **0**; local `auto` ની કિંમત **garbage**.

### 4. મેમરીના ભાગ (Memory layout)

| ભાગ | શું |
|---|---|
| **Text / Code** | પ્રોગ્રામની સૂચના |
| **Data / BSS** | global, static |
| **Heap** | `malloc` / `new` — હાથે છોડવું (`free` / `delete`), નહીં તો **Memory leak** |
| **Stack** | ફંક્શન કૉલ, local ચલ — આપમેળે છૂટે |

- **Garbage Collection:** Java, Python, JavaScript માં ન વપરાતી heap મેમરી **આપમેળે** ખાલી થાય; C / C++ માં **હાથે**.

### 5. સારા મોડ્યુલના ગુણ — **High Cohesion, Low Coupling**
- **Cohesion** = એક મોડ્યુલની અંદરની વાતો કેટલી **એક જ કામની** છે (વધુ સારું). સારાથી ખરાબ: **Functional** → Sequential → Communicational → Procedural → Temporal → Logical → **Coincidental**.
- **Coupling** = બે મોડ્યુલ એકબીજા પર કેટલા **આધારિત** (ઓછું સારું). સારાથી ખરાબ: **Data** → Stamp → Control → External → Common → **Content**.

### 6. બીજું
- **Function overloading:** એક નામ, જુદા parameters (C++, Java). **Default argument:** `def f(x, y=2)`. **Lambda:** નામ વગરનું ફંક્શન.
- **Library function** (printf, sqrt) vs **User-defined**. **Recursion** = પોતાને જ બોલાવે (અલગ પાનું).
- **Pure function:** સરખા input પર હંમેશા સરખું output, બહાર કંઈ બદલે નહીં.

## ટ્રિક
- **"Value = ઝેરોક્ષ, Reference = ઘરનું સરનામું".** ઝેરોક્ષ પર લખો તો અસલ ન બદલાય.
- **Coupling ઓછું, Cohesion વધુ** ("જોડાણ ઓછું, એકતા વધુ").
- Coincidental cohesion અને Content coupling = **સૌથી ખરાબ** (બંને "Co-Con").
- `static` ચલ **એક જ વાર** initialize થાય.

## ઉદાહરણ
**ઉદાહરણ 1 (static):**
```c
void f() { static int c = 0; c++; printf("%d ", c); }
int main() { f(); f(); f(); }
```
- c યાદ રહે → **1 2 3** (static વગર 1 1 1)

**ઉદાહરણ 2 (value):**
```c
void inc(int x) { x = x + 10; }
int main() { int a = 5; inc(a); printf("%d", a); }
```
- નકલ બદલાઈ → **5**

**ઉદાહરણ 3 (Python, mutable default):**
```python
def add(x, box=[]):
    box.append(x)
    return box
add(1); print(add(2))
```
- box એક જ વાર બને → **[1, 2]**

**ઉદાહરણ 4:** બે મોડ્યુલ ફક્ત સાદો ડેટા (parameters) આપ-લે કરે → કયું coupling? → **Data coupling** (શ્રેષ્ઠ)
