---
title_en: Data Centre — Last-minute Revision
---

The main points and tricks of every chapter on one page. If you cannot recall something, press the chapter title and read the full page.

### 1. [Data Centre Basics and Tiers](/ta-data-centre/data-centre-basics)

| Tier | Name | Redundancy | Uptime | Down in a year |
|---|---|---|---|---|
| **I** | Basic | **N** (nothing extra) | 99.671% | **28.8 hours** |
| **II** | Redundant components | **N+1** | 99.741% | **22 hours** |
| **III** | **Concurrently Maintainable** — repair without stopping | **N+1**, two paths (one active) | **99.982%** | **1.6 hours** |
| **IV** | **Fault Tolerant** — runs even with a fault | **2N / 2(N+1)**, two active paths | **99.995%** | **26.3 minutes** |

- Tier downtime: **"28 – 22 – 1.6 hours – 26 minutes"**.
- **Tier 3 = "**repair** without stopping" (Maintainable); Tier 4 = "runs even with a **fault**" (Fault Tolerant).**
- UPS = **minutes**, Generator = **hours**.
- PUE **cannot be less than** 1 — an option of 0.8 is wrong.

### 2. [Storage — DAS, NAS, SAN, RAID, Object](/ta-data-centre/storage-das-nas-san)

| RAID | Method | Minimum disks | Usable | How many may fail |
|---|---|---|---|---|
| **0** | **Striping** (pieces) | 2 | **N** (100%) | **0** — only speed |
| **1** | **Mirroring** (copy) | 2 | N/2 (50%) | 1 (in each pair) |
| **5** | Striping + **1 Parity** | **3** | **N − 1** | **1** |
| **6** | Striping + **2 Parity** | **4** | **N − 2** | **2** |
| **10** | Mirror + Stripe | 4 | N/2 | 1 from each pair |

- **N-AS = "a Network for files"; S-AN = "a separate network for blocks".** Read NAS backwards → SAN.
- RAID: **0 = Zero safety, 1 = two alike, 5 = 1 parity, 6 = 2 parity.**
- RAID 5 = (N − 1) × smallest disk; RAID 6 = (N − 2).
- "**S3**" → **Object**. "**Database**" → **Block/SAN**. "**Shared folder**" → **NAS**.

### 3. [Backup and Data Lifecycle Management](/ta-data-centre/backup-lifecycle)

| # | Stage | Care |
|---|---|---|
| 1 | **Create / Collect** | Give a class (public, secret) |
| 2 | **Store** | Encryption, RAID |
| 3 | **Use** | Who can see |
| 4 | **Share** | In a safe way |
| 5 | **Archive** | Cheap, slow place (Tape, Glacier) |
| 6 | **Destroy** | Erase — NIST 800-88 |

- **Archive = "old, rarely needed"; Backup = "present, in case it is lost".**
- **I = since yesterday, D = since Sunday (Full).**
- **Best against ransomware? → Offline / Immutable backup.**
- GFS: the son comes daily, the grandfather monthly.

### 4. [High Availability, BCP and Disaster Recovery](/ta-data-centre/ha-bcp-dr)

|  | **Hot site** | **Warm site** | **Cold site** |
|---|---|---|---|
| What is ready | **Everything + fresh data** | Equipment, data a little old | **Only space, electricity** |
| To start | **Minutes** | Hours | **Days–weeks** |
| Cost | **Most** | Medium | **Low** |

- **RPO = Past (backwards, data); RTO = Time (forwards, time).**
- **Hot = hot roti ready; Warm = dough is ready; Cold = only the kitchen.**
- **HA = "stands up quickly"; FT = "never falls".**
- BCP is the big circle, DR is inside it.

### 5. [Virtualization and Hypervisors](/ta-data-centre/virtualization)

|  | **Type 1 — Bare metal** | **Type 2 — Hosted** |
|---|---|---|
| Where it runs | **Directly on the hardware** | **On top of an OS** |
| Speed | **More** | Less |
| Security | More | Less |
| Where used | **Data centre, Cloud** | On a PC to learn/test |
| Examples | **VMware ESXi, Microsoft Hyper-V, Xen, KVM**, Nutanix AHV | **VirtualBox, VMware Workstation / Fusion**, Parallels |

- **Type 1 = 1 layer (direct); Type 2 = 2 layers (OS + hypervisor).**
- **V-Box = "a Box at home" → Type 2. ESXi, Hyper-V → Type 1.**
- "**Moving a running VM**" → **Live Migration (vMotion)**.
- VM = a whole house; Container = a room in the house.

### 6. [Containers, Kubernetes, Prometheus and Grafana](/ta-data-centre/containers-kubernetes)

|  | Part | What it does |
|---|---|---|
| **Control Plane** | **API Server** | The **door** for all (`kubectl` talks here) |
| (brain) | **etcd** | **key-value database** of the whole state |
|  | **Scheduler** | **On which node** a new Pod goes |
|  | **Controller Manager** | **Keeps** the desired state |
| **Worker Node** | **kubelet** | The node's manager |
| (hands) | **kube-proxy** | Network rules |
|  | **Container runtime** | containerd, CRI-O |

- **Pod** = the **smallest unit** — 1 or more containers, one IP · **ReplicaSet** = "always 3 copies" · **Deployment** = ReplicaSet + **Rolling update, Rollback** · **Service** = a **permanent address** even when Pods change — ClusterIP, NodePort, LoadBalancer · **Ingress** = HTTP way in from outside (domain → service) · **ConfigMap / Secret** = settings / passwords · **PersistentVolume** = permanent storage · **Namespace** = division · **DaemonSet / StatefulSet** = one on each node / databases · **HPA** = load rises → Pods increase automatically
- **Pod = the smallest** (not Container!) — a direct question.
- **etcd = memory, Scheduler = gives the place, kubelet = the node's manager.**
- **P = Pull + PromQL; G = Graph.**
- "**Keeps the desired state**" → Controller / Declarative.

### 7. [Cloud Computing (Services and Models)](/ta-data-centre/cloud-computing)
- **On-demand self-service** = yourself, at once, without asking anyone · **Broad network access** = by the internet, from any device · **Resource pooling** = shared equipment (**Multi-tenancy**) · **Rapid elasticity** = **grows and shrinks at once** as needed · **Measured service** = **measured and billed** by use
- **I-P-S = "bricks, flat, hotel".** Higher up → less work, less control.
- **5-3-4** = characteristics-services-deployment models.
- "**All ready, in the browser**" → SaaS; "**only code**" → PaaS; "**you choose the OS**" → IaaS.
- **CapEx = Capital (large, once), OpEx = Operating (monthly).**

### 8. [MeghRaj (GI Cloud), GCC and Data Sovereignty](/ta-data-centre/meghraj-gcc)
- 1. Application = Cloud Service Provider (AWS, Azure, Google, Jio, Yotta, ESDS, Sify…) · 2. Checking conditions, **Empanelment** = **MeitY** · 3. **Audit** = **STQC** (Standardisation Testing and Quality Certification) · 4. Buying = department → **GeM** portal
- **MeghRaj = GI Cloud = NIC + MeitY.** **STQC** audits, **MeitY** empanels.
- **GCC here = Government Community Cloud**, not "Global Capability Centre" (in Gujarat's GCC Policy it has that other meaning!).
- **Residency = Room (where), Sovereignty = Sarkar (whose law), Localisation = Law (duty).**

### 9. [Cloud Platforms — AWS, Azure, GCP, OpenStack, VMware](/ta-data-centre/cloud-platforms)

| Work | **AWS** | **Azure** | **GCP** |
|---|---|---|---|
| **VM** | **EC2** | Virtual Machines | Compute Engine |
| **Object storage** | **S3** | Blob Storage | Cloud Storage |
| Block storage | EBS | Managed Disks | Persistent Disk |
| File storage | EFS | Azure Files | Filestore |
| **Serverless** | **Lambda** | **Azure Functions** | Cloud Run functions |
| **SQL database** | **RDS**, Aurora | Azure SQL | Cloud SQL, Spanner |
| **NoSQL** | **DynamoDB** | Cosmos DB | Firestore, Bigtable |
| **Kubernetes** | **EKS** | **AKS** | **GKE** |
| PaaS | Elastic Beanstalk | App Service | **App Engine** |
| Network | **VPC** | VNet | VPC |
| **Identity** | **IAM** | **Entra ID** (old Azure AD) | Cloud IAM |
| CDN | CloudFront | Front Door | Cloud CDN |
| DNS | **Route 53** | Azure DNS | Cloud DNS |
| Data Warehouse | **Redshift** | Synapse / Fabric | **BigQuery** |
| Monitoring | **CloudWatch** | Azure Monitor | Cloud Monitoring |
| IaC | CloudFormation | ARM / Bicep | Deployment Manager / Terraform |

| Part | What it does | Like in AWS |
|---|---|---|
| **Nova** | **Compute** (VM) | EC2 |
| **Swift** | **Object storage** | S3 |
| **Cinder** | **Block storage** | EBS |
| **Neutron** | **Network** | VPC |
| **Keystone** | **Identity** | IAM |
| **Glance** | **Images** of VMs | AMI |
| **Horizon** | **Dashboard** | Console |
| **Heat** | Orchestration | CloudFormation |

- **S3 = 3 S (Simple Storage Service) → Object.** **EC2 = 2 C (Compute Cloud)**.
- OpenStack: **"Nova = new VM, Swift = files swiftly, Cinder = brick (block), Neutron = Network, Keystone = Key (identity)".**
- **EKS-AKS-GKE** = E(AWS Elastic), A(zure), G(oogle) + Kubernetes Service/Engine.
- In "Route 53", 53 = the **DNS port**.

### 10. [New Trends in Data Centres (Edge, Green, AI, SDDC)](/ta-data-centre/emerging-data-centre)

|  | **Edge** | **Fog** | **Cloud** |
|---|---|---|---|
| Where | **On / beside the device** | In between (LAN gateway) | Far, data centre |
| Latency | **Least (ms)** | Less | More |
| Power | Less | Medium | **Unlimited** |
| Without internet | Works | A little | No |
| Example | CCTV itself recognises a face | A factory's gateway | Analysis of many years |

- **Edge = the edge (near), Cloud = cloud (far), Fog = fog (in between).**
- **SDDC = SD-Compute + SD-Storage + SD-Network** — all three "SD".
- For PUE **less is good**; for Uptime **more is good**.
- "GPU + great heat" → **Liquid cooling**.
