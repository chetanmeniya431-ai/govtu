---
title_gu: ઑબ્જેક્ટ ઓરિએન્ટેડ પ્રોગ્રામિંગ (OOP)
title_en: Object-Oriented Programming Concepts
section: ta-programming
order: 5
marks_weight: 5
---

## આ શું છે?
- **OOP** = પ્રોગ્રામને **વસ્તુઓ (Objects)** માં વિચારવો — જેમાં **માહિતી (Data / Attributes)** અને **કામ (Methods)** બંને સાથે હોય.
- **Class** = નકશો / બીબું (Blueprint) · **Object** = તે બીબામાંથી બનેલી **ખરેખરી વસ્તુ (Instance)**.
  - Class = "Car" નો નકશો; Object = તમારી લાલ કાર, નંબર GJ-01.
- **Encapsulation, Abstraction, Inheritance, Polymorphism** = OOP ના **4 આધારસ્તંભ**.

## નિયમ
### 1. ચાર સ્તંભ

| સ્તંભ | અર્થ | રોજનું ઉદાહરણ | કોડમાં |
|---|---|---|---|
| **Encapsulation** | ડેટા + કામ **એક ડબ્બામાં**, બહારથી સીધો હાથ નહીં (**Data hiding**) | કૅપ્સૂલ; ATM | `private` + getter/setter |
| **Abstraction** | **જરૂરી જ** બતાવવું, અંદરની જટિલતા છુપાવવી | કારનું સ્ટિયરિંગ | `abstract class`, `interface` |
| **Inheritance** | એક class બીજાના ગુણ **વારસામાં** લે (is-a) | દીકરો-પિતા | `extends`, `:` |
| **Polymorphism** | **એક નામ, ઘણાં રૂપ** | "બોલો" → માણસ બોલે, કૂતરો ભસે | Overloading, Overriding |

### 2. Overloading vs Overriding (ખાસ)

| | **Overloading** | **Overriding** |
|---|---|---|
| ક્યાં | **એક જ class** | **parent – child** |
| parameters | **જુદા** | **સરખા** |
| ક્યારે નક્કી | **Compile time** (Static / Early binding) | **Runtime** (Dynamic / Late binding) |
| C++ | — | `virtual` ફંક્શન |

```java
class Animal { void sound() { System.out.print("..."); } }
class Dog extends Animal { void sound() { System.out.print("Bark"); } }
Animal a = new Dog();
a.sound();  // Bark — object કયો છે તે જોવાય, reference નહીં
```

### 3. Inheritance ના પ્રકાર
Single · Multilevel (દાદા → પિતા → દીકરો) · Hierarchical (એક પિતા, ઘણાં બાળક) · **Multiple (એક બાળક, બે પિતા)** · Hybrid.
- **Java, C# માં class થી Multiple inheritance નથી** — કારણ **Diamond problem**; `interface` થી થાય. C++ અને Python માં થાય.

### 4. Access modifiers

| | પોતાનો class | Child class | બહાર |
|---|---|---|---|
| **private** | ✔ | ✗ | ✗ |
| **protected** | ✔ | ✔ | ✗ (Java માં તે જ package ✔) |
| **public** | ✔ | ✔ | ✔ |

- Java માં default (કંઈ ન લખો) = તે જ **package**. C++ class નો default = **private**, struct નો = public.

### 5. Abstract class vs Interface

| | Abstract class | Interface |
|---|---|---|
| Object બને? | **ના** | **ના** |
| Method | શરીરવાળી + વગરની બંને | મુખ્યત્વે શરીર વગરની (Java 8+ `default`) |
| ચલ | કોઈ પણ | `public static final` |
| કેટલા | એક જ `extends` | ઘણા `implements` |

### 6. બીજા શબ્દો
- **Constructor:** object બને ત્યારે આપમેળે ચાલે, **class જેવું જ નામ, return type નહીં** · **Destructor** `~Class()` (C++) · Java માં **Garbage Collector**.
- **this** = ચાલુ object · **super** = parent · **static** = class નો, object નો નહીં · **final** = બદલી / વારસો / override નહીં.
- **Association** (સંબંધ) → **Aggregation** (નબળો has-a: વિભાગ–શિક્ષક) → **Composition** (મજબૂત has-a: ઘર–રૂમ; ઘર ગયું તો રૂમ ગયા).

### 7. SOLID (સારી ડિઝાઇન)
**S** — Single Responsibility (એક class, એક કામ) · **O** — Open/Closed (ઉમેરી શકાય, બદલ્યા વગર) · **L** — Liskov Substitution · **I** — Interface Segregation (નાનાં interface) · **D** — Dependency Inversion.

## ટ્રિક
- યાદ: **"A-P-I-E"** → Abstraction, Polymorphism, Inheritance, Encapsulation.
- **Abstraction = શું બતાવવું (design), Encapsulation = કેવી રીતે છુપાવવું (implementation).**
- "Over-**load** = **load** વધારો (parameters જુદા)", "Over-**ride** = ઉપર **સવાર** (parent ને બદલે)".
- Smalltalk = શુદ્ધ OOP · **Java 100% OOP નથી** (primitive int, char).

## ઉદાહરણ
**ઉદાહરણ 1:** બેંક એપમાં `balance` private છે અને ફક્ત `deposit()` થી બદલાય. કયો સિદ્ધાંત? → **Encapsulation**

**ઉદાહરણ 2:** `add(int,int)` અને `add(double,double)` એક class માં. → **Overloading = Compile-time polymorphism**

**ઉદાહરણ 3:** નીચેનામાંથી શેનો object ન બને? (A) concrete class (B) abstract class (C) child class (D) final class → **B**

**ઉદાહરણ 4:** "Car **has an** Engine" → **Composition / Aggregation** (is-a નહીં, તેથી Inheritance નહીં)
