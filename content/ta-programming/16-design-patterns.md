---
title_gu: ડિઝાઇન પેટર્ન (Design Patterns)
title_en: Basic Design Patterns (Singleton, Factory)
section: ta-programming
order: 16
marks_weight: 2
---

## આ શું છે?
- **Design Pattern (ડિઝાઇન પેટર્ન)** = વારંવાર આવતી સોફ્ટવેર સમસ્યાનો **અજમાવેલો, તૈયાર ઉકેલ** — ઘરના નકશાની જેમ, કોડ નહીં પણ **વિચાર**.
- **"Gang of Four" (GoF)** — Gamma, Helm, Johnson, Vlissides — 1994 ના પુસ્તકમાં **23 પેટર્ન**.
- પરીક્ષામાં **Singleton** અને **Factory** નામથી છે; બાકીનાં નામ ઓળખી શકો એટલું પૂરતું.

## નિયમ
### 1. ત્રણ પ્રકાર

| પ્રકાર | શેના માટે | ઉદાહરણ |
|---|---|---|
| **Creational** (5) | object **બનાવવાની** રીત | **Singleton, Factory Method, Abstract Factory**, Builder, Prototype |
| **Structural** (7) | class-object **જોડવાની** રીત | Adapter, Decorator, Facade, Proxy, Composite, Bridge, Flyweight |
| **Behavioral** (11) | object વચ્ચે **વાતચીત** | Observer, Strategy, Iterator, Command, State, Template Method … |

### 2. Singleton — "આખા પ્રોગ્રામમાં **એક જ** object"
- ઉપયોગ: **Database connection, Logger, Configuration, Print spooler**. રાષ્ટ્રપતિ જેવું — એક સમયે એક જ.

```java
class Config {
    private static Config obj;  // 1. static ચલ
    private Config() {}  // 2. private constructor
    public static Config getInstance() {  // 3. static method
        if (obj == null) obj = new Config();
        return obj;
    }
}
Config a = Config.getInstance();
Config b = Config.getInstance();  // a == b → true
```
- **3 ઓળખ:** private constructor · static ચલ · public static `getInstance()`.
- બે thread સાથે આવે તો બે object બની શકે → `synchronized` / enum વાપરો.
- ટીકા: global state જેવું → test કરવું અઘરું.

### 3. Factory — "કયો object બનાવવો તે **ફેક્ટરી** નક્કી કરે"
- વાપરનારને `new Circle()` લખવું ન પડે; ફક્ત કહે "circle આપો". નવો પ્રકાર ઉમેરો તો વાપરનારનો કોડ **બદલાય નહીં** (Open/Closed).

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
- **Factory Method** = child class નક્કી કરે કયો object · **Abstract Factory** = સંબંધિત object નો **આખો પરિવાર** (Windows બટન + Windows મેનુ).

### 4. બીજી ઓળખવાની

| પેટર્ન | એક લાઇન | ઉદાહરણ |
|---|---|---|
| **Observer** | એક બદલાય → બધાને **સૂચના** | YouTube Subscribe, event listener |
| **Strategy** | રીત (algorithm) બદલી શકાય | Payment: UPI / Card |
| **Adapter** | બે અસંગત જોડાણ વચ્ચે **કન્વર્ટર** | પ્લગ ઍડેપ્ટર |
| **Decorator** | object ને વધારાની શક્તિ, class બદલ્યા વગર | કોફી + દૂધ + ખાંડ |
| **Facade** | જટિલ સિસ્ટમનો **સાદો દરવાજો** | "Home Theatre ચાલુ" |
| **Proxy** | મૂળ object વતી | Cache, access control |
| **MVC** | Model – View – Controller | Laravel, Spring MVC (architecture pattern) |

## ટ્રિક
- **S = Single (એક જ)**, **F = Factory (ફેક્ટરી બનાવે)**, **O = Observe (જોઈ રહ્યા છે → Notify)**.
- પ્રશ્નમાં "**private constructor**" → Singleton. "**new શબ્દ છુપાવવો**" → Factory. "**subscribe / notify**" → Observer.
- 5 + 7 + 11 = **23**.

## ઉદાહરણ
**ઉદાહરણ 1:** આખી એપમાં એક જ Logger object જોઈએ. કઈ પેટર્ન? → **Singleton**

**ઉદાહરણ 2:** Singleton class નો constructor કેવો? → **private** (બહારથી `new` ન થાય)

**ઉદાહરણ 3:** "PDF / Word / Excel રિપોર્ટ" — વપરાશકર્તા પ્રકાર કહે, object બને. → **Factory**

**ઉદાહરણ 4:** Factory કયા GoF પ્રકારમાં? → **Creational**
