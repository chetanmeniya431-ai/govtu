---
title_gu: CAP થિયરમ (Distributed Database)
title_en: CAP Theorem and Distributed Databases
section: ta-database
order: 14
marks_weight: 2
---

## આ શું છે?
- **Distributed Database** = ડેટા **ઘણાં કમ્પ્યુટર (Node)** પર, પણ વપરાશકર્તાને એક જ લાગે — બેંકની ઘણી શાખા.
- **CAP Theorem (કૅપ થિયરમ)** = distributed સિસ્ટમમાં 3 ગુણમાંથી **એકસાથે ફક્ત 2** ની ખાતરી મળે. **એરિક બ્રુઅર (Eric Brewer), 2000**; સાબિતી Gilbert અને Lynch, 2002.
- ઉદાહરણ: બે શાખા વચ્ચેની ફોન લાઇન કપાઈ. ગ્રાહક પૈસા ઉપાડવા આવે. **કાં** "હમણાં નહીં" કહો (ખોટો હિસાબ ન થાય), **કાં** આપી દો (હિસાબ જુદો પડી શકે). બંને સાથે **ન** મળે.

## નિયમ
### 1. ત્રણ ગુણ

| | અર્થ | સાદું |
|---|---|---|
| **C — Consistency** | દરેક વાંચનને **સૌથી તાજો** ડેટા | બધે સરખું |
| **A — Availability** | દરેક વિનંતીને **જવાબ મળે** (તાજો હોય કે ન હોય) | હંમેશા ચાલુ |
| **P — Partition Tolerance** | node વચ્ચે **નેટવર્ક તૂટે** તો પણ સિસ્ટમ ચાલે | તૂટવું સહન કરે |

- **સાચી સમજ:** નેટવર્ક ક્યારેક તૂટવાનું જ → **P જરૂરી**. એટલે ખરી પસંદગી: **તૂટે ત્યારે C કે A?**

### 2. ત્રણ જોડી

| | શું છોડ્યું | ઉદાહરણ | ક્યાં |
|---|---|---|---|
| **CP** | Availability | **HBase, MongoDB** (default), Zookeeper, etcd | બેંક, સ્ટોક |
| **AP** | Consistency (તરતની) | **Cassandra, DynamoDB** (default), CouchDB | Social media, cart |
| **CA** | Partition tolerance | **એક જ સર્વરનું RDBMS** (MySQL, PostgreSQL) | distributed નથી |

<svg viewBox="0 0 300 150" width="300" height="150" role="img" aria-label="કેપ ત્રિકોણ: ખૂણે C, A, P; બાજુ પર CA, CP, AP">
  <polygon points="150,22 45,125 255,125" fill="#d1fae5" stroke="#059669" stroke-width="2"/>
  <g font-size="13" font-weight="bold" fill="#065f46" text-anchor="middle"><text x="150" y="16">C</text><text x="32" y="130">A</text><text x="268" y="130">P</text></g>
  <g font-size="11" fill="currentColor" text-anchor="middle"><text x="70" y="66">CA</text><text x="70" y="79">RDBMS</text><text x="232" y="66">CP</text><text x="236" y="79">HBase</text><text x="150" y="143">AP — Cassandra</text></g>
  <text x="150" y="98" font-size="11" fill="#065f46" text-anchor="middle">ફક્ત 2 મળે</text>
</svg>

### 3. CAP નો C અને ACID નો C — **જુદા!** (ફસામણી)

| CAP માં | ACID માં |
|---|---|
| **બધા node પર સરખો** ડેટા | ડેટાબેઝના **નિયમ (constraint) સચવાય** |

### 4. Consistency ના સ્તર
**Strong** (લખ્યું કે તરત બધે) → **Causal** → **Read-your-writes** (પોતાનું લખેલું પોતાને તરત) → **Eventual** (થોડી વારે બધે).
- **Quorum:** N નકલ, W લખવામાં, R વાંચવામાં. **R + W > N → Strong consistency**. ઉદાહરણ: N = 3, W = 2, R = 2 → 4 > 3 ✔

### 5. PACELC (CAP નું આગળનું)
- **P**artition હોય તો **A** કે **C**; **E**lse (સામાન્ય દિવસે) **L**atency (ઝડપ) કે **C**onsistency. — Daniel Abadi.

### 6. ACID vs BASE

| ACID | BASE |
|---|---|
| Strong consistency | **Eventual** consistency |
| Isolation | Availability પહેલાં |
| RDBMS | ઘણા NoSQL |
| બેંક | Social media |

### 7. Distributed Database ના શબ્દો
- **Fragmentation:** **Horizontal** (હારના ટુકડા — ગુજરાતની હાર અહીં), **Vertical** (કૉલમના ટુકડા, key બંનેમાં) · **Replication** (નકલ) · **Transparency** = ક્યાં છે તે વપરાશકર્તાને ખબર ન પડે · **2PC** (Two-Phase Commit) · **Consensus: Raft, Paxos** = બહુમતીથી એકમત.

## ટ્રિક
- **C-A-P = "Correct, Always-on, Partition"** — ત્રણમાંથી બે.
- **"ખોટો જવાબ કરતાં 'પછી આવો' સારું" → CP (બેંક)**. **"જૂનો જવાબ ચાલે, પણ જવાબ તો આપો" → AP (like, cart)**.
- "Distributed + CA" વિકલ્પ → વ્યવહારમાં **શક્ય નથી**.

## ઉદાહરણ
**ઉદાહરણ 1:** નેટવર્ક તૂટ્યું; ATM કહે "હાલ સેવા ઉપલબ્ધ નથી". કઈ પસંદગી? → **CP** (Consistency માટે Availability છોડી)

**ઉદાહરણ 2:** નેટવર્ક તૂટ્યું, છતાં Instagram ચાલે, પણ like ની સંખ્યા જૂની. → **AP** (Eventual consistency)

**ઉદાહરણ 3:** N = 5 નકલ. W = 3 હોય તો strong consistency માટે R ઓછામાં ઓછું? → R + 3 > 5 → **3**

**ઉદાહરણ 4:** CAP માં P નો અર્થ "Performance"? → **ના**, **Partition Tolerance**
