---
title_gu: Internet of Things (IoT)
title_en: "IoT: Architecture, Sensors, Protocols, Edge Computing and Smart Applications"
section: ta-emerging-tech
order: 9
marks_weight: 6
---

## આ શું છે?
- **IoT (Internet of Things, વસ્તુઓનું ઇન્ટરનેટ)** = પંખો, મીટર, ખેતર, ગાડી જેવી **વસ્તુઓ ઇન્ટરનેટથી જોડાય**, માહિતી મોકલે અને આદેશ માને.
- ઉદાહરણ: ખેતરમાં ભેજ માપતું સાધન → ફોન પર "જમીન સૂકી છે" → મોટર **આપમેળે ચાલુ**. અહીં માપનાર = **Sensor (સેન્સર)**, મોટર ચલાવનાર = **Actuator (એક્ચ્યુએટર)**.
- નામ આપનાર: **Kevin Ashton, 1999**.

## નિયમ
### 1. Architecture (રચના — ગોખો)

| 3 સ્તર | કામ | ઉદાહરણ |
|---|---|---|
| **1. Perception** (નીચે) | **જુએ-માપે** | Sensor, Actuator, RFID |
| **2. Network** | **મોકલે** | Wi-Fi, 4G/5G, LoRaWAN, Gateway |
| **3. Application** (ઉપર) | **વાપરે** | એપ, dashboard |

- **5 સ્તર:** Perception → **Transport** → **Processing** (Middleware) → Application → **Business**.
- **Gateway** = નાના સેન્સર અને ઇન્ટરનેટ વચ્ચેનો **દુભાષિયો**.

### 2. Sensor અને Actuator

| | **Sensor** | **Actuator** |
|---|---|---|
| કામ | દુનિયા → **સંકેત** (માપે) | સંકેત → **હલનચલન** (કરે) |
| ઉદાહરણ | તાપમાન (DHT11), ભેજ, **PIR** (હલનચલન), **Ultrasonic** (અંતર), LDR (પ્રકાશ), ગૅસ (MQ-2), GPS | મોટર, **relay**, વાલ્વ, પંખો, buzzer |

**મગજ:** **Arduino** (microcontroller — એક કામ), **ESP32** (Wi-Fi સાથે), **Raspberry Pi** (આખું નાનું **કમ્પ્યુટર**, Linux).

### 3. Protocol (ખૂબ અગત્યનું)

| Protocol | શું | યાદ |
|---|---|---|
| **MQTT** | **Publish–Subscribe**, વચ્ચે **Broker**; **TCP** (port 1883, TLS 8883); QoS 0, 1, 2 | WhatsApp ગ્રુપ જેવું |
| **CoAP** | **Request–Response**, HTTP જેવું હલકું; **UDP** (port 5683) | નાનું HTTP |
| **AMQP** | કતાર (queue), ભરોસાપાત્ર | બેંક |
| **HTTP** | સામાન્ય web | ભારે |

<svg viewBox="0 0 330 100" width="330" height="100" role="img" aria-label="MQTT: સેન્સર બ્રોકરને મોકલે, બ્રોકર ફોન અને ડેશબોર્ડને આપે">
  <defs><marker id="mqA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#059669"/></marker></defs>
  <g fill="#d1fae5" stroke="#059669"><rect x="5" y="35" width="80" height="30" rx="5"/><rect x="130" y="35" width="70" height="30" rx="5"/><rect x="250" y="8" width="75" height="28" rx="5"/><rect x="250" y="64" width="75" height="28" rx="5"/></g>
  <g stroke="#059669" stroke-width="2"><line x1="85" y1="50" x2="128" y2="50" marker-end="url(#mqA)"/><line x1="200" y1="44" x2="248" y2="24" marker-end="url(#mqA)"/><line x1="200" y1="56" x2="248" y2="76" marker-end="url(#mqA)"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="45" y="54">Sensor</text><text x="165" y="54">Broker</text><text x="287" y="26">ફોન</text><text x="287" y="82">Dashboard</text><text x="107" y="28">publish</text><text x="215" y="12">subscribe</text></g>
</svg>

**QoS:** **0** = વધુમાં વધુ 1 વાર (ખોવાય તો ખોવાય) · **1** = ઓછામાં ઓછું 1 વાર (બેવડાય) · **2** = **બરાબર** 1 વાર.

### 4. વાયરલેસ (અંતર પ્રમાણે)

| | અંતર | ખાસ |
|---|---|---|
| **NFC** | ~4 સેમી | ચુકવણી, કાર્ડ |
| **RFID** | સેમી થી મીટર | FASTag, સામાન |
| **BLE** (Bluetooth Low Energy) | 10–100 મી | ઘડિયાળ |
| **Zigbee** (IEEE 802.15.4) | 10–100 મી | **Mesh**, સ્માર્ટ ઘર |
| **Wi-Fi** | ~50–100 મી | વધુ ઝડપ, વધુ વીજળી |
| **LoRaWAN** | **2–15 કિમી** | **LPWAN**: લાંબું અંતર, ઓછી વીજળી, **ઓછો ડેટા**; ખેતર, મીટર |
| **NB-IoT** | કિમી | મોબાઇલ ટાવર પર, SIM |

- **6LoWPAN** = નાના સાધન પર **IPv6**.

### 5. Edge, Fog, Cloud

| | ક્યાં ગણતરી | મોડું (latency) |
|---|---|---|
| **Edge Computing** | **સાધન પર/પાસે** | સૌથી ઓછું |
| **Fog** | નજીકના gateway/server | મધ્યમ |
| **Cloud** | દૂર data centre | વધુ |

- **IoT માં Edge કેમ?** ઝડપી નિર્ણય (બ્રેક!), ઓછો ડેટા મોકલવો, ઇન્ટરનેટ જાય તોય ચાલે, ગોપનીયતા.

### 6. ઉપયોગ

| ક્ષેત્ર | |
|---|---|
| **Smart Meter** | વીજળી આપમેળે વંચાય (RDSS યોજના) |
| **Smart City** | પાર્કિંગ, કચરાપેટી, LED લાઇટ, ICCC |
| **Smart Home** | અવાજથી લાઇટ, AC, તાળું; CCTV ફોનમાં |
| **ખેતી** (Smart Agriculture) | ભેજ, હવામાન, ડ્રિપ |
| **આરોગ્ય** (IoMT) | ધબકારા, ECG |
| **કારખાનું** (**IIoT**, Industry 4.0) | મશીન બગડે **તે પહેલાં** ચેતવે (Predictive maintenance) |
| **જળ જીવન મિશન** | પાણીનો પ્રવાહ માપવો |

### 7. સુરક્ષા
નબળી કડી: **default password** (admin/admin), update નહીં, encryption નહીં. **Mirai Botnet (2016)** એ આવા લાખો કેમેરાથી DDoS કર્યું. ઉપાય: password બદલો, firmware update, **અલગ VLAN**, TLS. (ભારતમાં **CCTV** માટે STQC ચકાસણી ફરજિયાત.)

## ટ્રિક
- **Sensor = આંખ-કાન (લાવે); Actuator = હાથ (કરે).**
- **MQTT = TCP + Broker; CoAP = UDP + Request.** ("**C**oAP = **C**lient-server".)
- **દૂર + ઓછો ડેટા + વર્ષો ચાલે = LoRaWAN.**
- સ્તર નીચેથી: **P-N-A** ("**પહેલાં નજર, પછી અમલ**").
- **Arduino = કાબૂ; Raspberry Pi = કમ્પ્યુટર.**

## ઉદાહરણ
**ઉદાહરણ 1:** ભેજ ઓછો → પાણીનો વાલ્વ ખૂલ્યો. વાલ્વ શું? → **Actuator**

**ઉદાહરણ 2:** દર 5 મિનિટે 1 સંદેશ. દિવસે કેટલા? → 24 × 60 ÷ 5 = **288**

**ઉદાહરણ 3:** 1,000 સેન્સર × 288 × 50 byte = દિવસે? → 1,44,00,000 byte = **14.4 MB**

**ઉદાહરણ 4:** 8 કિમી દૂર ખેતર, બેટરી 5 વર્ષ ચલાવવી, દિવસે 10 આંકડા. → **LoRaWAN**

**ઉદાહરણ 5:** "તાપમાન" ના topic માં જોડાયેલા બધા ફોનને એકસાથે સંદેશ. → **MQTT**
