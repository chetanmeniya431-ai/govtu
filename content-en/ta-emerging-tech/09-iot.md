---
title_en: "IoT: Architecture, Sensors, Protocols, Edge Computing and Smart Applications"
---

## What is it?
- **IoT (Internet of Things)** = **things** like a fan, meter, field, car **are joined to the internet**, send information and obey orders.
- Example: a device that measures moisture in a field → "the soil is dry" on the phone → the motor **starts by itself**. Here what measures = **Sensor**, what runs the motor = **Actuator**.
- Named by: **Kevin Ashton, 1999**.

## Rules
### 1. Architecture (learn by heart)

| 3 layers | What it does | Example |
|---|---|---|
| **1. Perception** (bottom) | **Sees and measures** | Sensor, Actuator, RFID |
| **2. Network** | **Sends** | Wi-Fi, 4G/5G, LoRaWAN, Gateway |
| **3. Application** (top) | **Uses** | App, dashboard |

- **5 layers:** Perception → **Transport** → **Processing** (Middleware) → Application → **Business**.
- **Gateway** = the **interpreter** between small sensors and the internet.

### 2. Sensor and Actuator

| | **Sensor** | **Actuator** |
|---|---|---|
| Work | world → **signal** (measures) | signal → **movement** (does) |
| Examples | Temperature (DHT11), moisture, **PIR** (movement), **Ultrasonic** (distance), LDR (light), gas (MQ-2), GPS | Motor, **relay**, valve, fan, buzzer |

**Brain:** **Arduino** (microcontroller — one job), **ESP32** (with Wi-Fi), **Raspberry Pi** (a whole small **computer**, Linux).

### 3. Protocols (very important)

| Protocol | What | Remember |
|---|---|---|
| **MQTT** | **Publish–Subscribe**, a **Broker** in between; **TCP** (port 1883, TLS 8883); QoS 0, 1, 2 | Like a WhatsApp group |
| **CoAP** | **Request–Response**, light like HTTP; **UDP** (port 5683) | A small HTTP |
| **AMQP** | Queue, reliable | Bank |
| **HTTP** | Ordinary web | Heavy |

<svg viewBox="0 0 330 100" width="330" height="100" role="img" aria-label="MQTT: the sensor sends to the broker, the broker gives to phone and dashboard">
  <defs><marker id="mqA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#059669"/></marker></defs>
  <g fill="#d1fae5" stroke="#059669"><rect x="5" y="35" width="80" height="30" rx="5"/><rect x="130" y="35" width="70" height="30" rx="5"/><rect x="250" y="8" width="75" height="28" rx="5"/><rect x="250" y="64" width="75" height="28" rx="5"/></g>
  <g stroke="#059669" stroke-width="2"><line x1="85" y1="50" x2="128" y2="50" marker-end="url(#mqA)"/><line x1="200" y1="44" x2="248" y2="24" marker-end="url(#mqA)"/><line x1="200" y1="56" x2="248" y2="76" marker-end="url(#mqA)"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="45" y="54">Sensor</text><text x="165" y="54">Broker</text><text x="287" y="26">Phone</text><text x="287" y="82">Dashboard</text><text x="107" y="28">publish</text><text x="215" y="12">subscribe</text></g>
</svg>

**QoS:** **0** = at most 1 time (lost is lost) · **1** = at least 1 time (may repeat) · **2** = **exactly** 1 time.

### 4. Wireless (by distance)

| | Distance | Special |
|---|---|---|
| **NFC** | ~4 cm | Payment, cards |
| **RFID** | cm to metres | FASTag, goods |
| **BLE** (Bluetooth Low Energy) | 10–100 m | Watches |
| **Zigbee** (IEEE 802.15.4) | 10–100 m | **Mesh**, smart home |
| **Wi-Fi** | ~50–100 m | More speed, more power |
| **LoRaWAN** | **2–15 km** | **LPWAN**: long distance, low power, **little data**; fields, meters |
| **NB-IoT** | km | On mobile towers, SIM |

- **6LoWPAN** = **IPv6** on small devices.

### 5. Edge, Fog, Cloud

| | Where it calculates | Delay (latency) |
|---|---|---|
| **Edge Computing** | **On/near the device** | Least |
| **Fog** | Nearby gateway/server | Medium |
| **Cloud** | Far data centre | More |

- **Why Edge in IoT?** Quick decisions (brakes!), less data to send, works without internet, privacy.

### 6. Uses

| Field | |
|---|---|
| **Smart Meter** | Electricity is read by itself (RDSS scheme) |
| **Smart City** | Parking, dustbins, LED lights, ICCC |
| **Smart Home** | Lights, AC, lock by voice; CCTV on the phone |
| **Farming** (Smart Agriculture) | Moisture, weather, drip |
| **Health** (IoMT) | Heartbeat, ECG |
| **Factory** (**IIoT**, Industry 4.0) | Warns **before** a machine fails (Predictive maintenance) |
| **Jal Jeevan Mission** | Measuring the flow of water |

### 7. Security
Weak links: **default password** (admin/admin), no updates, no encryption. The **Mirai Botnet (2016)** did a DDoS with lakhs of such cameras. Remedy: change the password, firmware update, **separate VLAN**, TLS. (In India STQC checking is compulsory for **CCTV**.)

## Tricks
- **Sensor = eyes and ears (brings); Actuator = hands (does).**
- **MQTT = TCP + Broker; CoAP = UDP + Request.** ("**C**oAP = **C**lient-server".)
- **Far + little data + runs for years = LoRaWAN.**
- Layers from the bottom: **P-N-A** ("**see, send, use**").
- **Arduino = control; Raspberry Pi = computer.**

## Examples
**Example 1:** Low moisture → the water valve opened. What is the valve? → **Actuator**

**Example 2:** 1 message every 5 minutes. How many a day? → 24 × 60 ÷ 5 = **288**

**Example 3:** 1,000 sensors × 288 × 50 bytes = a day? → 1,44,00,000 bytes = **14.4 MB**

**Example 4:** A field 8 km away, battery must last 5 years, 10 readings a day. → **LoRaWAN**

**Example 5:** One message to all phones joined to the topic "temperature". → **MQTT**
