---
title_gu: ક્લાઉડ પ્લેટફોર્મ — AWS, Azure, GCP, OpenStack, VMware
title_en: "Cloud Platforms: AWS, Azure, GCP, OpenStack, VMware"
section: ta-data-centre
order: 9
marks_weight: 4
---

## આ શું છે?
- **AWS, Azure, GCP** = દુનિયાની ત્રણ મોટી **public cloud** કંપની — ત્રણ મોટા સુપરમાર્કેટ, એક જ ચીજ જુદા નામે.
- **OpenStack** = પોતાનું ક્લાઉડ બનાવવાનું **મફત (open-source)** સોફ્ટવેર.
- **VMware** = virtualization નું સૌથી જાણીતું નામ (**Broadcom** એ નવેમ્બર 2023 માં ખરીદ્યું).
- સિલેબસ કહે "**Awareness**" → **સેવાનું નામ અને કામ** ઓળખો.

## નિયમ
### 1. સેવા–નામનું કોષ્ટક (ગોખો)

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
| **AI** | **Bedrock**, SageMaker | Azure AI Foundry (OpenAI) | **Vertex AI** (Gemini) |
| જૂનો ડેટા | S3 **Glacier** | Archive tier | Archive |

### 2. કંપની વિશે

| | AWS | Azure | GCP |
|---|---|---|---|
| શરૂઆત | **2006** (S3, EC2) | **2010** | 2008 (App Engine) |
| ખાસ તાકાત | **સૌથી મોટું**, સૌથી વધુ સેવા | Windows, Office, Hybrid | **ડેટા, AI, Kubernetes** |
| ભારતમાં Region | **મુંબઈ (2016), હૈદરાબાદ (2022)** | પુણે, ચેન્નઈ, મુંબઈ | મુંબઈ, દિલ્હી NCR |

- બજારમાં ક્રમ: **AWS > Azure > GCP**. બીજા: Oracle Cloud (OCI), IBM Cloud, Alibaba. ભારતીય: **Yotta, ESDS, Jio, Tata Communications, CtrlS**.
- **Region** = વિસ્તાર · **Availability Zone (AZ)** = region ની અંદરનાં અલગ data centre (≥ 2–3) · **Edge location** = CDN.
- EC2 ભાડું: **On-Demand** (કલાકે) · **Reserved / Savings Plan** (1–3 વર્ષ, સસ્તું) · **Spot** (વધેલી ક્ષમતા, **90% સુધી સસ્તું**, ગમે ત્યારે પાછું લે).

### 3. OpenStack ના ભાગ (નામ–કામ પૂછાય)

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

- શરૂ: **NASA + Rackspace, 2010**. Python માં લખેલું. **IaaS, Private cloud** માટે.

### 4. VMware

| સાધન | કામ |
|---|---|
| **ESXi** | Type 1 hypervisor |
| **vCenter** | ઘણા ESXi એક જગ્યાએથી |
| **vSphere** | ESXi + vCenter |
| **vMotion** | **ચાલુ VM** ખસેડો |
| **NSX / vSAN** | Network / Storage virtualization |
| **Workstation / Fusion** | PC પર (Type 2) |

- મફત વિકલ્પ: **Proxmox VE**, KVM, Xen.

## ટ્રિક
- **S3 = 3 S (Simple Storage Service) → Object.** **EC2 = 2 C (Compute Cloud)**.
- OpenStack: **"Nova = નવું VM, Swift = સ્વિફ્ટ થી ફાઇલ, Cinder = ઈંટ (block), Neutron = Network, Keystone = Key (ઓળખ)".**
- **EKS-AKS-GKE** = E(AWS Elastic), A(zure), G(oogle) + Kubernetes Service/Engine.
- "Route 53" માં 53 = **DNS port**.

## ઉદાહરણ
**ઉદાહરણ 1:** AWS માં ફોટો અને backup રાખવા. → **S3**

**ઉદાહરણ 2:** OpenStack માં પાસવર્ડ-ઓળખ કોણ સંભાળે? → **Keystone**

**ઉદાહરણ 3:** રાત્રે ચાલતું, અટકે તો ચાલે એવું ગણતરીનું કામ સૌથી સસ્તામાં. → **Spot Instance**

**ઉદાહરણ 4:** Azure માં AWS Lambda જેવું? → **Azure Functions**
