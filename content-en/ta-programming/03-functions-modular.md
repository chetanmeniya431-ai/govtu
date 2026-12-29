---
title_en: Functions and Modular Programming
---

## What is it?
- **Function** = a named piece of code that does **one job**. Like a mixer: put in fruit (**input / parameter**), get juice (**output / return**).
- **Modular Programming** = splitting a big program into **small independent parts (Modules)**, just as a house is built room by room.
- Benefits: **Reusability**, easy to understand, can be tested separately, can be shared in a team, easy to maintain (Maintainability).

## Rules
### 1. Parts of a function

```c
int add(int a, int b);  // Declaration (Prototype)
int add(int a, int b) {  // Definition; a, b = Formal parameters
    return a + b;
}
int s = add(3, 4);  // Call; 3, 4 = Actual parameters (Arguments)
```

### 2. Call by Value vs Call by Reference (often asked)

| | **Call by Value** | **Call by Reference** |
|---|---|---|
| What is sent | A **copy** of the value | The **address** |
| Original variable | **Does not change** | **Changes** |
| Memory | More (a copy) | Less |
| Language | **C (always value)**, Java (value) | C++ `&`; same effect in C with a pointer |

```c
void swap(int *x, int *y) { int t = *x; *x = *y; *y = t; }
swap(&a, &b);  // now a and b really change
```
- In Java the object's **reference itself is passed by value** → its inner value can be changed, but the object itself cannot be replaced.
- **Python = "Call by object reference"**: a list changes (mutable), int / string do not (immutable).

### 3. Scope and Lifetime

| Type | Where it is visible (Scope) | How long it lives |
|---|---|---|
| **Local** | In that function / block | Until the function ends |
| **Global** | In the whole program | The whole program |
| **static (local)** | In the function | **The whole program** — remembers its value |

**Storage classes in C:** `auto` (default), `register` (CPU register), `static`, `extern` (a variable from another file).
- The starting value of `static` and global is **0**; of a local `auto` it is **garbage**.

### 4. Memory layout

| Part | What |
|---|---|
| **Text / Code** | Program instructions |
| **Data / BSS** | global, static |
| **Heap** | `malloc` / `new` — must be freed by hand (`free` / `delete`), otherwise **Memory leak** |
| **Stack** | Function calls, local variables — freed automatically |

- **Garbage Collection:** in Java, Python and JavaScript, unused heap memory is freed **automatically**; in C / C++ **by hand**.

### 5. Qualities of a good module — **High Cohesion, Low Coupling**
- **Cohesion** = how far the things inside one module serve **one job** (more is better). Best to worst: **Functional** → Sequential → Communicational → Procedural → Temporal → Logical → **Coincidental**.
- **Coupling** = how much two modules **depend** on each other (less is better). Best to worst: **Data** → Stamp → Control → External → Common → **Content**.

### 6. Other points
- **Function overloading:** one name, different parameters (C++, Java). **Default argument:** `def f(x, y=2)`. **Lambda:** a function without a name.
- **Library function** (printf, sqrt) vs **User-defined**. **Recursion** = a function that calls itself (separate page).
- **Pure function:** same input always gives the same output, and it changes nothing outside.

## Tricks
- **"Value = a photocopy, Reference = the house address."** Writing on the photocopy does not change the original.
- **Low Coupling, high Cohesion** ("fewer ties, more unity").
- Coincidental cohesion and Content coupling = **the worst** (both are "Co-Con").
- A `static` variable is initialised **only once**.

## Examples
**Example 1 (static):**
```c
void f() { static int c = 0; c++; printf("%d ", c); }
int main() { f(); f(); f(); }
```
- c is remembered → **1 2 3** (without static 1 1 1)

**Example 2 (value):**
```c
void inc(int x) { x = x + 10; }
int main() { int a = 5; inc(a); printf("%d", a); }
```
- Only the copy changed → **5**

**Example 3 (Python, mutable default):**
```python
def add(x, box=[]):
    box.append(x)
    return box
add(1); print(add(2))
```
- box is created only once → **[1, 2]**

**Example 4:** Two modules exchange only simple data (parameters) → which coupling? → **Data coupling** (the best)
