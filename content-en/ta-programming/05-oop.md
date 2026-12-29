---
title_en: Object-Oriented Programming Concepts
---

## What is it?
- **OOP** = thinking of a program as **Objects**, where **Data (Attributes)** and **work (Methods)** stay together.
- **Class** = a plan / mould (Blueprint) · **Object** = a **real thing (Instance)** made from that mould.
  - Class = the plan of a "Car"; Object = your red car, number GJ-01.
- **Encapsulation, Abstraction, Inheritance, Polymorphism** = the **4 pillars** of OOP.

## Rules
### 1. The four pillars

| Pillar | Meaning | Daily example | In code |
|---|---|---|---|
| **Encapsulation** | Data + work **in one box**, no direct touch from outside (**Data hiding**) | Capsule; ATM | `private` + getter/setter |
| **Abstraction** | Show **only what is needed**, hide the complexity inside | Steering wheel of a car | `abstract class`, `interface` |
| **Inheritance** | One class **inherits** the features of another (is-a) | Father and son | `extends`, `:` |
| **Polymorphism** | **One name, many forms** | "Speak" → a person talks, a dog barks | Overloading, Overriding |

### 2. Overloading vs Overriding (important)

| | **Overloading** | **Overriding** |
|---|---|---|
| Where | **Same class** | **parent – child** |
| parameters | **Different** | **Same** |
| When decided | **Compile time** (Static / Early binding) | **Runtime** (Dynamic / Late binding) |
| C++ | — | `virtual` function |

```java
class Animal { void sound() { System.out.print("..."); } }
class Dog extends Animal { void sound() { System.out.print("Bark"); } }
Animal a = new Dog();
a.sound();  // Bark — it looks at the actual object, not the reference
```

### 3. Types of Inheritance
Single · Multilevel (grandfather → father → son) · Hierarchical (one father, many children) · **Multiple (one child, two parents)** · Hybrid.
- **Java and C# have no Multiple inheritance through classes** — because of the **Diamond problem**; it is possible through `interface`. C++ and Python allow it.

### 4. Access modifiers

| | Own class | Child class | Outside |
|---|---|---|---|
| **private** | ✔ | ✗ | ✗ |
| **protected** | ✔ | ✔ | ✗ (in Java, same package ✔) |
| **public** | ✔ | ✔ | ✔ |

- In Java, default (nothing written) = the same **package**. The default of a C++ class = **private**, of a struct = public.

### 5. Abstract class vs Interface

| | Abstract class | Interface |
|---|---|---|
| Can an object be made? | **No** | **No** |
| Method | Both with and without a body | Mainly without a body (Java 8+ `default`) |
| Variable | Any | `public static final` |
| How many | Only one `extends` | Many `implements` |

### 6. Other terms
- **Constructor:** runs automatically when an object is made; **same name as the class, no return type** · **Destructor** `~Class()` (C++) · in Java the **Garbage Collector**.
- **this** = the current object · **super** = the parent · **static** = belongs to the class, not the object · **final** = cannot be changed / inherited / overridden.
- **Association** (a link) → **Aggregation** (weak has-a: department–teacher) → **Composition** (strong has-a: house–room; if the house goes, the rooms go too).

### 7. SOLID (good design)
**S** — Single Responsibility (one class, one job) · **O** — Open/Closed (can be extended without being modified) · **L** — Liskov Substitution · **I** — Interface Segregation (small interfaces) · **D** — Dependency Inversion.

## Tricks
- Remember: **"A-P-I-E"** → Abstraction, Polymorphism, Inheritance, Encapsulation.
- **Abstraction = what to show (design), Encapsulation = how to hide it (implementation).**
- "Over-**load** = add more **load** (different parameters)", "Over-**ride** = **ride** over the parent (replaces it)".
- Smalltalk = pure OOP · **Java is not 100% OOP** (primitive int, char).

## Examples
**Example 1:** In a bank app, `balance` is private and changes only through `deposit()`. Which principle? → **Encapsulation**

**Example 2:** `add(int,int)` and `add(double,double)` in one class. → **Overloading = Compile-time polymorphism**

**Example 3:** Of which of these can no object be made? (A) concrete class (B) abstract class (C) child class (D) final class → **B**

**Example 4:** "Car **has an** Engine" → **Composition / Aggregation** (not is-a, so not Inheritance)
