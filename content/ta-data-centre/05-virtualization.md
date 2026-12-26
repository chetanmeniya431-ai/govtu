---
title_gu: વર્ચ્યુઅલાઇઝેશન અને હાઇપરવાઇઝર
title_en: Virtualization, Virtual Machines and Hypervisors
section: ta-data-centre
order: 5
marks_weight: 4
---

## આ શું છે?
- **Virtualization (વર્ચ્યુઅલાઇઝેશન)** = **એક સાચા કમ્પ્યુટરને ઘણાં કાલ્પનિક** કમ્પ્યુટરમાં વહેંચવું — એક મોટા મકાનના **ફ્લૅટ**: દરેકનો પોતાનો દરવાજો, પણ પાયો એક.
- **Virtual Machine (VM)** = સોફ્ટવેરથી બનેલું આખું કમ્પ્યુટર — પોતાનું OS, RAM, ડિસ્ક.
- **Hypervisor (હાઇપરવાઇઝર / VMM)** = VM બનાવનાર અને સંભાળનાર સોફ્ટવેર — ફ્લૅટનો **બિલ્ડર-મેનેજર**.
- **કેમ?** સામાન્ય સર્વર ઘણીવાર ફક્ત 10–15% વપરાય → 10 સર્વરનું કામ 1–2 માં.

## નિયમ
### 1. Hypervisor ના 2 પ્રકાર (અગત્યનું)

| | **Type 1 — Bare metal** | **Type 2 — Hosted** |
|---|---|---|
| ક્યાં ચાલે | **સીધું હાર્ડવેર** પર | **OS ની ઉપર** |
| ઝડપ | **વધુ** | ઓછી |
| સુરક્ષા | વધુ | ઓછી |
| ક્યાં | **Data centre, Cloud** | PC પર ભણવા/ચકાસવા |
| ઉદાહરણ | **VMware ESXi, Microsoft Hyper-V, Xen, KVM**, Nutanix AHV | **VirtualBox, VMware Workstation / Fusion**, Parallels |

- KVM Linux kernel ને જ hypervisor બનાવે → સામાન્ય રીતે **Type 1** ગણાય.

<svg viewBox="0 0 330 135" width="330" height="135" role="img" aria-label="Type 1 માં hypervisor સીધું hardware પર, Type 2 માં OS ઉપર">
  <g fill="#d1fae5" stroke="#059669"><rect x="10" y="100" width="140" height="22"/><rect x="10" y="74" width="140" height="24"/><rect x="10" y="38" width="66" height="34"/><rect x="84" y="38" width="66" height="34"/><rect x="180" y="100" width="140" height="22"/><rect x="180" y="76" width="140" height="22"/><rect x="180" y="52" width="140" height="22"/><rect x="180" y="22" width="66" height="28"/><rect x="254" y="22" width="66" height="28"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="80" y="115">Hardware</text><text x="80" y="90">Hypervisor (Type 1)</text><text x="43" y="59">VM 1</text><text x="117" y="59">VM 2</text><text x="250" y="115">Hardware</text><text x="250" y="91">Host OS</text><text x="250" y="67">Hypervisor (Type 2)</text><text x="213" y="40">VM 1</text><text x="287" y="40">VM 2</text></g>
</svg>

### 2. Virtualization ના પ્રકાર (સિલેબસમાં નામથી)

| પ્રકાર | શું | ઉદાહરણ |
|---|---|---|
| **Server Virtualization** | એક સર્વર → ઘણાં VM | ESXi |
| **Storage Virtualization** | ઘણી ડિસ્ક → **એક મોટો pool** | SAN volume, vSAN, Ceph |
| **Network Virtualization** | એક નેટવર્ક → ઘણાં virtual | VLAN, VXLAN, NSX |
| **Desktop (VDI)** | તમારું desktop સર્વર પર, સ્ક્રીન તમારી | Citrix, Azure Virtual Desktop |
| **Application** | એપ સ્થાપ્યા વગર ચાલે | App-V |
| **Data** | જુદા ડેટા એક જગ્યાએ દેખાય | Denodo |

### 3. Full, Para અને Hardware-assisted
- **Full virtualization** = Guest OS **બદલ્યા વગર** (તેને ખબર જ નથી) · **Para-virtualization** = Guest OS **બદલેલું**, hypervisor સાથે સીધી વાત (Xen) → ઝડપી · **Hardware-assisted** = CPU ની મદદ — **Intel VT-x, AMD-V** (BIOS માં ચાલુ કરવું).

### 4. ફાયદા અને ખામી

| ફાયદા | ખામી |
|---|---|
| **ઓછાં સર્વર** (Consolidation) → વીજળી, જગ્યા, ખર્ચ બચે | એક સર્વર બગડે → **ઘણાં VM** બંધ |
| નવું VM **મિનિટમાં** | Hypervisor હુમલો — **VM Escape** |
| **Snapshot, Clone**, Template | **VM Sprawl** (બેકાબૂ વધતાં VM) |
| **Live Migration (vMotion)** — ચાલુ VM બીજા સર્વર પર, બંધ કર્યા વગર | લાઇસન્સ ખર્ચ |
| અલગતા, ટેસ્ટિંગ (Sandbox) | થોડી ઝડપ ઘટે |
| **DR** સહેલું — VM એક ફાઇલ | |

- **Overcommit** = ભૌતિક કરતાં વધુ vCPU/RAM વહેંચવું · **vCPU, vRAM, vNIC, vDisk (VMDK, VHD, QCOW2)** · **Host** = સાચું મશીન, **Guest** = VM.

### 5. Virtualization vs Cloud
- Virtualization = **ટેકનિક** (એકમાંથી ઘણાં); Cloud = તેના પર ઊભી **સેવા** (ભાડે, આપમેળે, ઇન્ટરનેટથી). **Virtualization એ cloud નો પાયો છે.**

## ટ્રિક
- **Type 1 = 1 સ્તર (સીધું); Type 2 = 2 સ્તર (OS + hypervisor).**
- **V-Box = "Box ઘરે" → Type 2. ESXi, Hyper-V → Type 1.**
- "**ચાલુ VM ખસેડવું**" → **Live Migration (vMotion)**.
- VM = આખું ઘર; Container = ઘરનો રૂમ.

## ઉદાહરણ
**ઉદાહરણ 1:** ડેટા સેન્ટરમાં VMware ESXi. કયો પ્રકાર? → **Type 1 (Bare metal)**

**ઉદાહરણ 2:** 20 જૂનાં સર્વર, દરેક 10% વપરાય; નવા સર્વરને 70% સુધી ભરવાં (સરખી શક્તિ). કેટલાં જોઈએ? → 20 × 10 = 200% ÷ 70 = 2.86 → **3**

**ઉદાહરણ 3:** VM ધીમું; "Virtualization disabled" દેખાય. ક્યાં ઠીક કરવું? → **BIOS/UEFI — VT-x / AMD-V**

**ઉદાહરણ 4:** update પહેલાં તે ક્ષણની સ્થિતિ સાચવવી, બગડે તો પાછા જવા. → **Snapshot**
