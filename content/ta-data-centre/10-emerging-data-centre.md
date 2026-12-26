---
title_gu: ડેટા સેન્ટરના નવા પ્રવાહ (Edge, Green, AI, SDDC)
title_en: "Emerging Trends: Edge, Green Data Centres, AIOps, SDDC"
section: ta-data-centre
order: 10
marks_weight: 4
---

## આ શું છે?
- **Edge Computing (એજ)** = ગણતરી **ડેટા જ્યાં બને ત્યાં જ** — દરેક નાની વાત માટે ગાંધીનગર ન પૂછો, તલાટી જાતે નિર્ણય લે.
- **Green Data Centre (ગ્રીન)** = **ઓછી વીજળી, ઓછું પાણી, ઓછો કાર્બન** વાપરતું ડેટા સેન્ટર.
- **AI in Data Centre Operations (AIOps)** = AI પોતે ઠંડક સંભાળે, ખામી **પહેલાં** ઓળખે.
- **SDDC (Software-Defined Data Centre)** = સર્વર, સ્ટોરેજ, નેટવર્ક — **બધું સોફ્ટવેરથી** ગોઠવાય અને આપમેળે ચાલે.

## નિયમ
### 1. Edge vs Cloud vs Fog

| | **Edge** | **Fog** | **Cloud** |
|---|---|---|---|
| ક્યાં | **સાધન પર / બાજુમાં** | વચ્ચે (LAN gateway) | દૂર, data centre |
| Latency | **સૌથી ઓછી (ms)** | ઓછી | વધુ |
| શક્તિ | ઓછી | મધ્યમ | **અમર્યાદ** |
| ઇન્ટરનેટ વગર | ચાલે | થોડું | ના |
| ઉદાહરણ | CCTV પોતે ચહેરો ઓળખે | ફેક્ટરીનું gateway | વર્ષોનું વિશ્લેષણ |

- ફાયદો: ઝડપ, **bandwidth બચે**, ગોપનીયતા. ખામી: ઘણી જગ્યાએ સંભાળ, સુરક્ષા. **5G MEC** = ટાવર પાસે edge.

### 2. Green Data Centre
- **PUE** (1.0 આદર્શ), **WUE** (પાણી: L/kWh), **CUE** (કાર્બન). ભારતમાં **BIS** એ PUE માપવાનું ધોરણ **IS/ISO/IEC 30134-2** અપનાવ્યું (2026).

| ઉપાય | કેવી રીતે |
|---|---|
| **Renewable energy** | સૌર, પવન; **PPA** |
| **Free cooling** | બહારની ઠંડી હવા/પાણી |
| **Hot/Cold aisle containment** | ગરમ-ઠંડી હવા ભેગી ન થાય |
| **Liquid / Immersion cooling** | પ્રવાહીમાં સર્વર ડુબાડો — **AI GPU** માટે |
| **Virtualization** | ઓછાં સર્વર |
| **ગરમીનો ફરી ઉપયોગ** | મકાન ગરમ કરવા |
| તાપમાન વધારો | ASHRAE: 18–27°C ચાલે |

- પ્રમાણપત્ર: **LEED, IGBC, GRIHA, BEE Star**. ભારતનું લક્ષ્ય **Net Zero 2070**. ગુજરાત નીતિ: **51% ગ્રીન વીજળી**.

### 3. AI અને ડેટા સેન્ટર — બે બાજુ

| **AI for DC** (AI મદદ કરે) | **DC for AI** (AI માટે DC) |
|---|---|
| **Predictive maintenance** — ડિસ્ક બગડશે તે પહેલાં | **GPU** સર્વર, ઘણી વીજળી (rack દીઠ 40–100+ kW) |
| ઠંડકનો કાબૂ (Google **DeepMind** — ઠંડકની વીજળી ~**40%** ઘટી, 2016) | Liquid cooling |
| Log માં અજુગતું શોધે, ચેતવણી ઓછી કરે | "**AI Factory**" |
| Capacity planning | Google–**વિશાખાપટ્ટનમ** AI hub (~$15 અબજ) |

- **AIOps ના પગલાં:** Observe (ભેગું) → Engage (સમજો) → Act (આપમેળે સુધારો).

### 4. SDDC — ચાર ભાગ

| ભાગ | શું |
|---|---|
| **SDC — Compute** | Server virtualization (VM) |
| **SDS — Storage** | vSAN, Ceph |
| **SDN — Network** | NSX, OpenFlow |
| **Management / Automation** | Policy થી આપમેળે |

- **HCI (Hyper-Converged Infrastructure)** = compute + storage + network **એક જ box** માં સોફ્ટવેરથી (Nutanix, vSAN) → SDDC નો સાદો રસ્તો.
- શબ્દ પ્રચલિત: VMware (2012). ફાયદો: ઝડપ, આપમેળે, હાર્ડવેર કંપનીથી મુક્ત. પડકાર: કૌશલ્ય, જટિલતા.

### 5. બીજા પ્રવાહ
**Modular / Micro data centre** · **Underwater** (Microsoft Project Natick — સફળ પ્રયોગ, હવે બંધ) · **નાના પરમાણુ રિએક્ટર (SMR)** થી વીજળીની યોજના · **Lights-out** (માણસ વગર) · **Space data centre** ના પ્રયોગ.

## ટ્રિક
- **Edge = કિનારો (નજીક), Cloud = વાદળ (દૂર), Fog = ધુમ્મસ (વચ્ચે).**
- **SDDC = SD-Compute + SD-Storage + SD-Network** — ત્રણેય "SD".
- PUE **ઓછો સારો**; Uptime **વધુ સારો**.
- "GPU + ભારે ગરમી" → **Liquid cooling**.

## ઉદાહરણ
**ઉદાહરણ 1:** ડ્રાઇવર વગરની ગાડીએ 10 ms માં બ્રેક મારવી. ક્યાં ગણતરી? → **Edge**

**ઉદાહરણ 2:** PUE 2.0 થી 1.25. IT load 500 kW. બચત? → 1,000 − 625 = **375 kW**

**ઉદાહરણ 3:** ડિસ્ક બગડે તે પહેલાં બદલવી. → **Predictive maintenance (AIOps)**

**ઉદાહરણ 4:** compute, storage, network બધું સોફ્ટવેર-નિયમથી. → **SDDC**
