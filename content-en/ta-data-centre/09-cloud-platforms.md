---
title_en: "Cloud Platforms: AWS, Azure, GCP, OpenStack, VMware"
---

## What is it?
- **AWS, Azure, GCP** = the three big **public cloud** companies of the world — three big supermarkets, the same things under different names.
- **OpenStack** = **free (open-source)** software to build your own cloud.
- **VMware** = the best-known name in virtualization (bought by **Broadcom** in November 2023).
- The syllabus says "**Awareness**" → know the **name and job of each service**.

## Rules
### 1. Table of services and names (learn by heart)

| Job | **AWS** | **Azure** | **GCP** |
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
| **AI** | **Bedrock**, SageMaker | Azure AI Foundry (OpenAI) | **Vertex AI** (Gemini) |
| Old data | S3 **Glacier** | Archive tier | Archive |

### 2. About the companies

| | AWS | Azure | GCP |
|---|---|---|---|
| Began | **2006** (S3, EC2) | **2010** | 2008 (App Engine) |
| Special strength | **Largest**, most services | Windows, Office, Hybrid | **Data, AI, Kubernetes** |
| Region in India | **Mumbai (2016), Hyderabad (2022)** | Pune, Chennai, Mumbai | Mumbai, Delhi NCR |

- Order in the market: **AWS > Azure > GCP**. Others: Oracle Cloud (OCI), IBM Cloud, Alibaba. Indian: **Yotta, ESDS, Jio, Tata Communications, CtrlS**.
- **Region** = an area · **Availability Zone (AZ)** = separate data centres inside a region (≥ 2–3) · **Edge location** = CDN.
- EC2 rent: **On-Demand** (by the hour) · **Reserved / Savings Plan** (1–3 years, cheaper) · **Spot** (spare capacity, **up to 90% cheaper**, can be taken back any time).

### 3. Parts of OpenStack (name–job is asked)

| Part | What it does | Like in AWS |
|---|---|---|
| **Nova** | **Compute** (VM) | EC2 |
| **Swift** | **Object storage** | S3 |
| **Cinder** | **Block storage** | EBS |
| **Neutron** | **Network** | VPC |
| **Keystone** | **Identity** | IAM |
| **Glance** | VM **Images** | AMI |
| **Horizon** | **Dashboard** | Console |
| **Heat** | Orchestration | CloudFormation |

- Started by: **NASA + Rackspace, 2010**. Written in Python. For **IaaS, Private cloud**.

### 4. VMware

| Tool | What it does |
|---|---|
| **ESXi** | Type 1 hypervisor |
| **vCenter** | Many ESXi from one place |
| **vSphere** | ESXi + vCenter |
| **vMotion** | Move a **running VM** |
| **NSX / vSAN** | Network / Storage virtualization |
| **Workstation / Fusion** | On a PC (Type 2) |

- Free options: **Proxmox VE**, KVM, Xen.

## Tricks
- **S3 = 3 S (Simple Storage Service) → Object.** **EC2 = 2 C (Compute Cloud)**.
- OpenStack: **"Nova = a new VM, Swift = files swiftly (object), Cinder = a brick (block), Neutron = Network, Keystone = Key (identity)".**
- **EKS-AKS-GKE** = E(AWS Elastic), A(zure), G(oogle) + Kubernetes Service/Engine.
- In "Route 53", 53 = the **DNS port**.

## Examples
**Example 1:** To keep photos and backups in AWS. → **S3**

**Example 2:** In OpenStack, who looks after passwords and identity? → **Keystone**

**Example 3:** Calculation work at night that may be interrupted, as cheaply as possible. → **Spot Instance**

**Example 4:** What is like AWS Lambda in Azure? → **Azure Functions**
