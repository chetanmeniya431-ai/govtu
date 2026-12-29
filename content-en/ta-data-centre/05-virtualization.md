---
title_en: Virtualization, Virtual Machines and Hypervisors
---

## What is it?
- **Virtualization** = dividing **one real computer into many virtual** computers — like the **flats** of a big building: each has its own door, but one foundation.
- **Virtual Machine (VM)** = a whole computer made by software — its own OS, RAM, disk.
- **Hypervisor (VMM)** = the software that makes and manages VMs — the **builder-manager** of the flats.
- **Why?** An ordinary server is often used only 10–15% → the work of 10 servers in 1–2.

## Rules
### 1. The 2 types of Hypervisor (important)

| | **Type 1 — Bare metal** | **Type 2 — Hosted** |
|---|---|---|
| Where it runs | **Directly on hardware** | **On top of an OS** |
| Speed | **More** | Less |
| Security | More | Less |
| Where | **Data centre, Cloud** | On a PC, for learning/testing |
| Examples | **VMware ESXi, Microsoft Hyper-V, Xen, KVM**, Nutanix AHV | **VirtualBox, VMware Workstation / Fusion**, Parallels |

- KVM turns the Linux kernel itself into a hypervisor → usually counted as **Type 1**.

<svg viewBox="0 0 330 135" width="330" height="135" role="img" aria-label="In Type 1 the hypervisor is directly on hardware, in Type 2 on top of an OS">
  <g fill="#d1fae5" stroke="#059669"><rect x="10" y="100" width="140" height="22"/><rect x="10" y="74" width="140" height="24"/><rect x="10" y="38" width="66" height="34"/><rect x="84" y="38" width="66" height="34"/><rect x="180" y="100" width="140" height="22"/><rect x="180" y="76" width="140" height="22"/><rect x="180" y="52" width="140" height="22"/><rect x="180" y="22" width="66" height="28"/><rect x="254" y="22" width="66" height="28"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="80" y="115">Hardware</text><text x="80" y="90">Hypervisor (Type 1)</text><text x="43" y="59">VM 1</text><text x="117" y="59">VM 2</text><text x="250" y="115">Hardware</text><text x="250" y="91">Host OS</text><text x="250" y="67">Hypervisor (Type 2)</text><text x="213" y="40">VM 1</text><text x="287" y="40">VM 2</text></g>
</svg>

### 2. Types of Virtualization (named in the syllabus)

| Type | What | Example |
|---|---|---|
| **Server Virtualization** | One server → many VMs | ESXi |
| **Storage Virtualization** | Many disks → **one big pool** | SAN volume, vSAN, Ceph |
| **Network Virtualization** | One network → many virtual | VLAN, VXLAN, NSX |
| **Desktop (VDI)** | Your desktop is on the server, the screen is yours | Citrix, Azure Virtual Desktop |
| **Application** | An app runs without installing | App-V |
| **Data** | Different data seen in one place | Denodo |

### 3. Full, Para and Hardware-assisted
- **Full virtualization** = Guest OS **not changed** (it does not know) · **Para-virtualization** = Guest OS **changed**, talks directly with the hypervisor (Xen) → faster · **Hardware-assisted** = help from the CPU — **Intel VT-x, AMD-V** (turn on in BIOS).

### 4. Benefits and drawbacks

| Benefits | Drawbacks |
|---|---|
| **Fewer servers** (Consolidation) → saves power, space, cost | One server fails → **many VMs** stop |
| A new VM **in minutes** | Attack on the hypervisor — **VM Escape** |
| **Snapshot, Clone**, Template | **VM Sprawl** (VMs growing out of control) |
| **Live Migration (vMotion)** — a running VM moves to another server without stopping | Licence cost |
| Separation, testing (Sandbox) | A little slower |
| **DR** is easy — a VM is one file | |

- **Overcommit** = giving out more vCPU/RAM than physically present · **vCPU, vRAM, vNIC, vDisk (VMDK, VHD, QCOW2)** · **Host** = the real machine, **Guest** = the VM.

### 5. Virtualization vs Cloud
- Virtualization = a **technique** (many from one); Cloud = a **service** built on it (rented, automatic, over the internet). **Virtualization is the foundation of the cloud.**

## Tricks
- **Type 1 = 1 layer (direct); Type 2 = 2 layers (OS + hypervisor).**
- **V-Box = "a Box at home" → Type 2. ESXi, Hyper-V → Type 1.**
- "**Moving a running VM**" → **Live Migration (vMotion)**.
- VM = a whole house; Container = a room in the house.

## Examples
**Example 1:** VMware ESXi in a data centre. Which type? → **Type 1 (Bare metal)**

**Example 2:** 20 old servers, each used 10%; new servers may be filled to 70% (same power). How many are needed? → 20 × 10 = 200% ÷ 70 = 2.86 → **3**

**Example 3:** A VM is slow; it shows "Virtualization disabled". Where to fix it? → **BIOS/UEFI — VT-x / AMD-V**

**Example 4:** Save the state of the moment before an update, to go back if it fails. → **Snapshot**
