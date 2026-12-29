---
title_en: Basic Design Patterns (Singleton, Factory)
---

## What is it?
- **Design Pattern** = a **tried, ready solution** to a software problem that comes again and again — like a house plan, it is an **idea**, not code.
- **"Gang of Four" (GoF)** — Gamma, Helm, Johnson, Vlissides — gave **23 patterns** in their 1994 book.
- The syllabus names **Singleton** and **Factory**; for the rest, knowing the names is enough.

## Rules
### 1. Three types

| Type | What for | Examples |
|---|---|---|
| **Creational** (5) | Ways to **create** objects | **Singleton, Factory Method, Abstract Factory**, Builder, Prototype |
| **Structural** (7) | Ways to **join** classes and objects | Adapter, Decorator, Facade, Proxy, Composite, Bridge, Flyweight |
| **Behavioral** (11) | **Communication** between objects | Observer, Strategy, Iterator, Command, State, Template Method … |

### 2. Singleton — "**only one** object in the whole program"
- Uses: **Database connection, Logger, Configuration, Print spooler**. Like the President — only one at a time.

```java
class Config {
    private static Config obj;  // 1. static variable
    private Config() {}  // 2. private constructor
    public static Config getInstance() {  // 3. static method
        if (obj == null) obj = new Config();
        return obj;
    }
}
Config a = Config.getInstance();
Config b = Config.getInstance();  // a == b → true
```
- **3 signs:** private constructor · static variable · public static `getInstance()`.
- If two threads come together, two objects may be made → use `synchronized` / enum.
- Criticism: like a global state → hard to test.

### 3. Factory — "the **factory** decides which object to make"
- The user need not write `new Circle()`; they just say "give me a circle". When a new type is added, the user's code **does not change** (Open/Closed).

```java
class ShapeFactory {
    static Shape get(String type) {
        if (type.equals("circle")) return new Circle();
        if (type.equals("square")) return new Square();
        throw new IllegalArgumentException(type);
    }
}
Shape s = ShapeFactory.get("circle");
```
- **Factory Method** = the child class decides which object · **Abstract Factory** = a **whole family** of related objects (Windows button + Windows menu).

### 4. Others to recognise

| Pattern | One line | Example |
|---|---|---|
| **Observer** | One changes → all are **notified** | YouTube Subscribe, event listener |
| **Strategy** | The method (algorithm) can be swapped | Payment: UPI / Card |
| **Adapter** | A **converter** between two that do not fit | Plug adapter |
| **Decorator** | Extra power to an object without changing the class | Coffee + milk + sugar |
| **Facade** | A **simple door** to a complex system | "Home Theatre on" |
| **Proxy** | Acts on behalf of the real object | Cache, access control |
| **MVC** | Model – View – Controller | Laravel, Spring MVC (architecture pattern) |

## Tricks
- **S = Single (only one)**, **F = Factory (the factory makes it)**, **O = Observe (they are watching → Notify)**.
- "**private constructor**" in the question → Singleton. "**hide the word new**" → Factory. "**subscribe / notify**" → Observer.
- 5 + 7 + 11 = **23**.

## Examples
**Example 1:** Only one Logger object is needed in the whole app. Which pattern? → **Singleton**

**Example 2:** What kind of constructor does a Singleton class have? → **private** (no `new` from outside)

**Example 3:** "PDF / Word / Excel report" — the user names the type and the object is made. → **Factory**

**Example 4:** Factory belongs to which GoF type? → **Creational**
