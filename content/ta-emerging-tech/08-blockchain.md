---
title_gu: Blockchain ટેકનોલોજી
title_en: "Blockchain: Distributed Ledger, Consensus, Smart Contracts and Cryptography"
section: ta-emerging-tech
order: 8
marks_weight: 6
---

## આ શું છે?
- **Blockchain (બ્લૉકચેઇન)** = એક **ખાતાવહી**, જેની નકલ **ઘણા લોકો પાસે** હોય, અને જૂનું પાનું કોઈ **છાનામાના બદલી ન શકે**.
- ગામની મંડળી: હિસાબ એક જ મંત્રીના ચોપડે હોય તો તે ફેરવી શકે. પણ **દરેક સભ્યના ઘરે** એક-એક નકલ હોય અને દરેક પાના પર **આગલા પાનાની સહી** હોય, તો એક જણ ફેરફાર કરે તે તરત પકડાય. એ જ બ્લૉકચેઇન.
- **Distributed Ledger (વિતરિત ખાતાવહી)** = આ "ઘણી નકલ"વાળો ચોપડો. **DLT** તેનું ટૂંકું નામ; Blockchain તેનો **એક પ્રકાર**.

## નિયમ
### 1. એક Block માં શું હોય

<svg viewBox="0 0 340 92" width="340" height="92" role="img" aria-label="ત્રણ બ્લૉક: દરેક બ્લૉકમાં આગલા બ્લૉકનો હેશ">
  <defs><marker id="bcA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#059669"/></marker></defs>
  <g fill="#d1fae5" stroke="#059669"><rect x="4" y="10" width="96" height="66" rx="6"/><rect x="122" y="10" width="96" height="66" rx="6"/><rect x="240" y="10" width="96" height="66" rx="6"/></g>
  <g stroke="#059669" stroke-width="2"><line x1="122" y1="62" x2="102" y2="62" marker-end="url(#bcA)"/><line x1="240" y1="62" x2="220" y2="62" marker-end="url(#bcA)"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="52" y="26" font-weight="bold">Genesis</text><text x="52" y="46">Hash: A1</text><text x="52" y="66">Prev: 0</text><text x="170" y="26" font-weight="bold">Block 2</text><text x="170" y="46">Hash: B7</text><text x="170" y="66">Prev: A1</text><text x="288" y="26" font-weight="bold">Block 3</text><text x="288" y="46">Hash: C4</text><text x="288" y="66">Prev: B7</text></g>
</svg>

| ભાગ | કામ |
|---|---|
| **Data** | વ્યવહાર |
| **Timestamp** | સમય |
| **Previous Hash** | આગલા block ની **સહી** — આ જ **સાંકળ** |
| **Nonce** | એક વાર વપરાતો આંકડો (mining માં) |
| **Merkle Root** | બધા વ્યવહારનો **એક** hash |

- પહેલો block = **Genesis Block**.
- **Hash (હેશ)** = લખાણની આંગળીની છાપ (**SHA-256**). થોડો ફેરફાર → આખો hash જુદો:

```text
A pays B 100  →  d1347af6c758…
A pays B 900  →  9e5c47e869af…
```

### 2. Blockchain ની ખાસિયત
**Decentralised** (કોઈ એક માલિક નહીં) · **Immutable** (બદલાય નહીં) · **Transparent** · **Consensus** (બધાની સંમતિ) · **Traceable** (આખો ઇતિહાસ).

### 3. પ્રકાર

| પ્રકાર | કોણ જોડાય | ઉદાહરણ |
|---|---|---|
| **Public** (Permissionless) | કોઈ પણ | **Bitcoin, Ethereum** |
| **Private** (Permissioned) | **એક** સંસ્થા નક્કી કરે | કંપનીનો અંદરનો |
| **Consortium** (Federated) | **ઘણી** સંસ્થા મળીને | બેંકોનું જૂથ; **Hyperledger Fabric** |
| **Hybrid** | અમુક ખુલ્લું, અમુક બંધ | જમીન રેકર્ડ |

### 4. Consensus Mechanism (સંમતિની રીત — ખૂબ અગત્યનું)

| રીત | નવો block કોણ ઉમેરે | ખાસ |
|---|---|---|
| **Proof of Work (PoW)** | જે **અઘરો કોયડો** પહેલાં ઉકેલે (**miner**) | **Bitcoin**; ખૂબ **વીજળી** |
| **Proof of Stake (PoS)** | જેણે સિક્કા **દાવ પર** મૂક્યા (**validator**) | **Ethereum** (સપ્ટે. 2022 થી); વીજળી ~99.9% ઓછી |
| **DPoS** | **ચૂંટાયેલા** પ્રતિનિધિ | |
| **PBFT** | મતદાન; 1/3 થી ઓછા ખોટા હોય તો ચાલે | Permissioned |
| **PoA** | જાણીતી, **ભરોસાપાત્ર** સંસ્થા | સરકારી |

- **Mining ખરેખર:** "A pays B 100 #…" ની પાછળ એવો nonce શોધો કે hash **000** થી શરૂ થાય → nonce = **16732** → hash `00026bc33256…`. શોધવું **અઘરું**, તપાસવું **સહેલું**.
- **51% Attack** = અડધાથી વધુ તાકાત એક હાથમાં → છેતરપિંડી શક્ય. **Double Spending** = એક જ સિક્કો બે વાર; consensus તે રોકે.

### 5. Smart Contract
- **Smart Contract** = blockchain પરનો **પોતે અમલ થતો** કરાર: "જો… તો…". ઉદાહરણ: **વરસાદ 100 મિમીથી ઓછો → વીમાના પૈસા આપમેળે ખેડૂતને.**
- વિચાર: **Nick Szabo** (1990ના દાયકામાં); લોકપ્રિય: **Ethereum** (Vitalik Buterin, 2015); ભાષા **Solidity**; ફી = **Gas**. બહારની માહિતી (વરસાદ) લાવે તે **Oracle**.

### 6. Cryptography અને સિક્કા
- **Hash** = બદલાયું કે નહીં; **Digital Signature** (private key થી સહી, public key થી ચકાસણી) = કોણે કર્યું. **Private key ખોવાય = બધું ગયું.**

| મુદ્દો | વિગત |
|---|---|
| **Bitcoin** | **Satoshi Nakamoto**, લેખ 2008, શરૂ **3 જાન્યુ. 2009**; મહત્તમ **2.1 કરોડ** સિક્કા |
| **NFT** | Non-Fungible Token — **એકમાત્ર** ડિજિટલ વસ્તુ |
| **DApp, DeFi** | વિકેન્દ્રિત એપ, નાણાં |
| **e₹ (CBDC)** | **RBI** નો ડિજિટલ રૂપિયો — **કાયદેસર ચલણ** (1 નવે. / 1 ડિસે. 2022) |

- ભારતમાં crypto પર **30% વેરો + 1% TDS** (2022); તે **ચલણ નથી**.
- **P2P (Peer-to-peer)** = વચ્ચે સર્વર નહીં, બધા node સરખા · **Fork** = નિયમ બદલાતાં chain ના ફાંટા: **Soft fork** (જૂના node પણ ચાલે) · **Hard fork** (જૂના ન ચાલે → બે chain, જેમ કે Ethereum Classic).

### 7. ભારત અને ઉપયોગ

| **National Blockchain Framework** | વિગત |
|---|---|
| શરૂ | **4 સપ્ટેમ્બર 2024**, MeitY, ₹64.76 કરોડ |
| ભાગ | **Vishvasya** (Blockchain-as-a-Service), **NBFLite** (startup માટે sandbox), **Praamaanik** (અસલી એપ ચકાસણી), National Blockchain Portal |
| ચેઇન | Certificate, Document, **Property**, Judiciary, Logistics; 34 કરોડ+ દસ્તાવેજ ચકાસાયા (ઑક્ટો. 2025) |

**ઉપયોગ:** માર્કશીટ/દાખલા, જમીન રેકર્ડ, દવાની supply chain, મતદાન (પ્રયોગ), વીમો, સીમા પાર ચુકવણી.

## ટ્રિક
- **Work = મહેનત (વીજળી); Stake = દાવ (સિક્કા); Authority = ઓળખ.**
- **BITCOIN = PoW, ETHEREUM = હવે PoS.**
- "Immutable" = **I**-mutable = ન બદલાય. ભૂલ સુધારવી હોય તો **નવો** વ્યવહાર ઉમેરો.
- **દરેક blockchain એ DLT છે; દરેક DLT blockchain નથી.**
- **CBDC ≠ Cryptocurrency** (એક સરકારનું, બીજું ખાનગી).

## ઉદાહરણ
**ઉદાહરણ 1:** Block 2 નો ડેટા કોઈએ બદલ્યો. શું થાય? → તેનો hash બદલાય → Block 3 ના **Previous Hash સાથે મેળ ન ખાય** → પકડાય

**ઉદાહરણ 2:** 5 બેંક મળીને ચલાવે, બહારનું કોઈ ન જોડાય. પ્રકાર? → **Consortium**

**ઉદાહરણ 3:** ફ્લાઇટ 3 કલાક મોડી → વળતર આપમેળે. શું? → **Smart Contract**

**ઉદાહરણ 4:** PBFT માં 10 node. કેટલા ખોટા હોય તોય ચાલે? → n = 3f + 1 → 10 = 3f + 1 → f = **3**
