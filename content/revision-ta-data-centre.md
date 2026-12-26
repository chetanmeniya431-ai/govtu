---
title_gu: ડેટા સેન્ટર અને ક્લાઉડ — છેલ્લી રિવિઝન
title_en: Data Centre — Last-minute Revision
---

દરેક પ્રકરણના મુખ્ય મુદ્દા અને ટ્રિક, એક જ પાના પર. કંઈ યાદ ન આવે તો પ્રકરણનું શીર્ષક દબાવી આખું પાનું વાંચો.

### 1. [ડેટા સેન્ટરના પાયા અને Tier](/ta-data-centre/data-centre-basics)

| Tier | નામ | Redundancy | Uptime | વર્ષે બંધ |
|---|---|---|---|---|
| **I** | Basic | **N** (કંઈ વધારાનું નહીં) | 99.671% | **28.8 કલાક** |
| **II** | Redundant components | **N+1** | 99.741% | **22 કલાક** |
| **III** | **Concurrently Maintainable** — બંધ કર્યા વગર સમારકામ | **N+1**, બે રસ્તા (એક ચાલુ) | **99.982%** | **1.6 કલાક** |
| **IV** | **Fault Tolerant** — ખામી આવે તો પણ ચાલુ | **2N / 2(N+1)**, બે ચાલુ રસ્તા | **99.995%** | **26.3 મિનિટ** |

- Tier બંધ સમય: **"28 – 22 – 1.6 કલાક – 26 મિનિટ"**.
- **Tier 3 = "બંધ કર્યા વગર **સમારકામ**" (Maintainable); Tier 4 = "**ખામી** આવે તો પણ ચાલે" (Fault Tolerant).**
- UPS = **મિનિટ**, Generator = **કલાક**.
- PUE 1 થી **ઓછો શક્ય નથી** — વિકલ્પમાં 0.8 હોય તો ખોટો.

### 2. [સ્ટોરેજ — DAS, NAS, SAN, RAID, Object](/ta-data-centre/storage-das-nas-san)

| RAID | રીત | ઓછામાં ઓછી ડિસ્ક | વાપરવા મળે | કેટલી બગડે તો ચાલે |
|---|---|---|---|---|
| **0** | **Striping** (ટુકડા) | 2 | **N** (100%) | **0** — ફક્ત ઝડપ |
| **1** | **Mirroring** (નકલ) | 2 | N/2 (50%) | 1 (દરેક જોડીમાં) |
| **5** | Striping + **1 Parity** | **3** | **N − 1** | **1** |
| **6** | Striping + **2 Parity** | **4** | **N − 2** | **2** |
| **10** | Mirror + Stripe | 4 | N/2 | દરેક જોડીમાંથી 1 |

- **N-AS = "File ની Network"; S-AN = "Block નું અલગ નેટવર્ક".** NAS ઊંધું વાંચો → SAN.
- RAID: **0 = Zero સુરક્ષા, 1 = બે સરખી, 5 = 1 parity, 6 = 2 parity.**
- RAID 5 = (N − 1) × નાની ડિસ્ક; RAID 6 = (N − 2).
- "**S3**" → **Object**. "**ડેટાબેઝ**" → **Block/SAN**. "**શેર ફોલ્ડર**" → **NAS**.

### 3. [બૅકઅપ અને ડેટા લાઇફસાઇકલ મેનેજમેન્ટ](/ta-data-centre/backup-lifecycle)

| # | તબક્કો | ધ્યાન |
|---|---|---|
| 1 | **Create / Collect** | વર્ગ આપો (જાહેર, ગુપ્ત) |
| 2 | **Store** | એન્ક્રિપ્શન, RAID |
| 3 | **Use** | કોણ જોઈ શકે |
| 4 | **Share** | સુરક્ષિત રીતે |
| 5 | **Archive** | સસ્તી, ધીમી જગ્યા (Tape, Glacier) |
| 6 | **Destroy** | ભૂંસો — NIST 800-88 |

- **Archive = "જૂનું, ભાગ્યે જોઈએ"; Backup = "હાલનું, ખોવાય તો".**
- **I = ગઈકાલ પછીનું, D = રવિવાર (Full) પછીનું.**
- **ransomware સામે કયું શ્રેષ્ઠ? → Offline / Immutable backup.**
- GFS: દીકરો રોજ મળે, દાદા મહિને.

### 4. [હાઈ એવેલેબિલિટી, BCP અને ડિઝાસ્ટર રિકવરી](/ta-data-centre/ha-bcp-dr)

|  | **Hot site** | **Warm site** | **Cold site** |
|---|---|---|---|
| શું તૈયાર | **બધું + તાજો ડેટા** | સાધન, ડેટા થોડો જૂનો | **ફક્ત જગ્યા, વીજળી** |
| ચાલુ થવા | **મિનિટ** | કલાક | **દિવસ–અઠવાડિયાં** |
| ખર્ચ | **સૌથી વધુ** | મધ્યમ | **ઓછો** |

- **RPO = Pichhe (પાછળ, ડેટા); RTO = Time (આગળ, સમય).**
- **Hot = ગરમ રોટલી તૈયાર; Warm = લોટ બાંધેલો; Cold = ફક્ત રસોડું.**
- **HA = "જલદી ઊભો થાય"; FT = "પડે જ નહીં".**
- BCP મોટું વર્તુળ, DR અંદરનું.

### 5. [વર્ચ્યુઅલાઇઝેશન અને હાઇપરવાઇઝર](/ta-data-centre/virtualization)

|  | **Type 1 — Bare metal** | **Type 2 — Hosted** |
|---|---|---|
| ક્યાં ચાલે | **સીધું હાર્ડવેર** પર | **OS ની ઉપર** |
| ઝડપ | **વધુ** | ઓછી |
| સુરક્ષા | વધુ | ઓછી |
| ક્યાં | **Data centre, Cloud** | PC પર ભણવા/ચકાસવા |
| ઉદાહરણ | **VMware ESXi, Microsoft Hyper-V, Xen, KVM**, Nutanix AHV | **VirtualBox, VMware Workstation / Fusion**, Parallels |

- **Type 1 = 1 સ્તર (સીધું); Type 2 = 2 સ્તર (OS + hypervisor).**
- **V-Box = "Box ઘરે" → Type 2. ESXi, Hyper-V → Type 1.**
- "**ચાલુ VM ખસેડવું**" → **Live Migration (vMotion)**.
- VM = આખું ઘર; Container = ઘરનો રૂમ.

### 6. [કન્ટેનર, Kubernetes, Prometheus અને Grafana](/ta-data-centre/containers-kubernetes)

|  | ભાગ | કામ |
|---|---|---|
| **Control Plane** | **API Server** | બધાનો **દરવાજો** (`kubectl` અહીં વાત કરે) |
| (મગજ) | **etcd** | બધી સ્થિતિનો **key-value ડેટાબેઝ** |
|  | **Scheduler** | નવું Pod **કયા node** પર |
|  | **Controller Manager** | જોઈતી સ્થિતિ **જાળવે** |
| **Worker Node** | **kubelet** | node નો મેનેજર |
| (હાથ) | **kube-proxy** | નેટવર્ક નિયમ |
|  | **Container runtime** | containerd, CRI-O |

- **Pod** = **સૌથી નાનું એકમ** — 1 કે વધુ container, એક IP · **ReplicaSet** = "હંમેશા 3 નકલ" · **Deployment** = ReplicaSet + **Rolling update, Rollback** · **Service** = Pod બદલાય તો પણ **કાયમી સરનામું** — ClusterIP, NodePort, LoadBalancer · **Ingress** = બહારથી HTTP રસ્તો (domain → service) · **ConfigMap / Secret** = સેટિંગ / પાસવર્ડ · **PersistentVolume** = કાયમી સંગ્રહ · **Namespace** = વિભાગ · **DaemonSet / StatefulSet** = દરેક node પર એક / ડેટાબેઝ · **HPA** = ભાર વધે → Pod આપમેળે વધે
- **Pod = સૌથી નાનું** (Container નહીં!) — સીધો પ્રશ્ન.
- **etcd = યાદશક્તિ, Scheduler = જગ્યા ફાળવનાર, kubelet = node નો મેનેજર.**
- **P = Pull + PromQL; G = Graph.**
- "**જોઈતી સ્થિતિ જાળવે**" → Controller / Declarative.

### 7. [ક્લાઉડ કમ્પ્યુટિંગ (સેવા અને મોડેલ)](/ta-data-centre/cloud-computing)
- **On-demand self-service** = જાતે, તરત, કોઈને પૂછ્યા વગર · **Broad network access** = ઇન્ટરનેટથી, કોઈ પણ સાધનથી · **Resource pooling** = સહિયારાં સાધન (**Multi-tenancy**) · **Rapid elasticity** = જરૂર પ્રમાણે **તરત વધ-ઘટ** · **Measured service** = વાપરો તેટલું **માપ અને બિલ**
- **I-P-S = "ઈંટ, ફ્લૅટ, હોટેલ".** જેમ ઉપર → તેમ ઓછું કામ, ઓછો કાબૂ.
- **5-3-4** = ગુણ-સેવા-ગોઠવણી.
- "**બધું તૈયાર, બ્રાઉઝરમાં**" → SaaS; "**ફક્ત કોડ**" → PaaS; "**OS તમે પસંદ કરો**" → IaaS.
- **CapEx = Capital (એક વાર મોટો), OpEx = Operating (મહિને).**

### 8. [MeghRaj (GI Cloud), GCC અને ડેટા સાર્વભૌમત્વ](/ta-data-centre/meghraj-gcc)
- 1. અરજી = Cloud Service Provider (AWS, Azure, Google, Jio, Yotta, ESDS, Sify…) · 2. શરતો તપાસ, **Empanelment** = **MeitY** · 3. **Audit** = **STQC** (Standardisation Testing and Quality Certification) · 4. ખરીદી = વિભાગ → **GeM** પોર્ટલ
- **MeghRaj = GI Cloud = NIC + MeitY.** Audit કરે **STQC**, empanel કરે **MeitY**.
- **GCC અહીં = Government Community Cloud**, "Global Capability Centre" નહીં (ગુજરાતની GCC Policy માં તે બીજો અર્થ છે!).
- **Residency = Room (ક્યાં), Sovereignty = Sarkar (કોનો કાયદો), Localisation = Law (ફરજ).**

### 9. [ક્લાઉડ પ્લેટફોર્મ — AWS, Azure, GCP, OpenStack, VMware](/ta-data-centre/cloud-platforms)

| કામ | **AWS** | **Azure** | **GCP** |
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
| નેટવર્ક | **VPC** | VNet | VPC |
| **ઓળખ** | **IAM** | **Entra ID** (જૂનું Azure AD) | Cloud IAM |
| CDN | CloudFront | Front Door | Cloud CDN |
| DNS | **Route 53** | Azure DNS | Cloud DNS |
| Data Warehouse | **Redshift** | Synapse / Fabric | **BigQuery** |
| Monitoring | **CloudWatch** | Azure Monitor | Cloud Monitoring |
| IaC | CloudFormation | ARM / Bicep | Deployment Manager / Terraform |

| ભાગ | કામ | AWS જેવું |
|---|---|---|
| **Nova** | **Compute** (VM) | EC2 |
| **Swift** | **Object storage** | S3 |
| **Cinder** | **Block storage** | EBS |
| **Neutron** | **Network** | VPC |
| **Keystone** | **ઓળખ (Identity)** | IAM |
| **Glance** | VM ની **Image** | AMI |
| **Horizon** | **Dashboard** | Console |
| **Heat** | Orchestration | CloudFormation |

- **S3 = 3 S (Simple Storage Service) → Object.** **EC2 = 2 C (Compute Cloud)**.
- OpenStack: **"Nova = નવું VM, Swift = સ્વિફ્ટ થી ફાઇલ, Cinder = ઈંટ (block), Neutron = Network, Keystone = Key (ઓળખ)".**
- **EKS-AKS-GKE** = E(AWS Elastic), A(zure), G(oogle) + Kubernetes Service/Engine.
- "Route 53" માં 53 = **DNS port**.

### 10. [ડેટા સેન્ટરના નવા પ્રવાહ (Edge, Green, AI, SDDC)](/ta-data-centre/emerging-data-centre)

|  | **Edge** | **Fog** | **Cloud** |
|---|---|---|---|
| ક્યાં | **સાધન પર / બાજુમાં** | વચ્ચે (LAN gateway) | દૂર, data centre |
| Latency | **સૌથી ઓછી (ms)** | ઓછી | વધુ |
| શક્તિ | ઓછી | મધ્યમ | **અમર્યાદ** |
| ઇન્ટરનેટ વગર | ચાલે | થોડું | ના |
| ઉદાહરણ | CCTV પોતે ચહેરો ઓળખે | ફેક્ટરીનું gateway | વર્ષોનું વિશ્લેષણ |

- **Edge = કિનારો (નજીક), Cloud = વાદળ (દૂર), Fog = ધુમ્મસ (વચ્ચે).**
- **SDDC = SD-Compute + SD-Storage + SD-Network** — ત્રણેય "SD".
- PUE **ઓછો સારો**; Uptime **વધુ સારો**.
- "GPU + ભારે ગરમી" → **Liquid cooling**.
