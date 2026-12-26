---
title_gu: DevOps અને CI/CD
title_en: DevOps and CI/CD
section: ta-software-eng
order: 11
marks_weight: 4
---

## આ શું છે?
- પહેલાં **Development ટીમ** કોડ લખી "લો, હવે તમારું કામ" કહી **Operations ટીમ**ને આપી દેતી; તૂટે તો બંને એકબીજા પર દોષ.
- **DevOps = Development + Operations** — બંને **સાથે મળીને**, આપમેળે (Automation), નાના-નાના ફેરફાર ઝડપથી અને સલામત રીતે મૂકે.
- **CI/CD Pipeline** = કોડ લખ્યા પછીનો **આપોઆપ ચાલતો પટ્ટો (Conveyor belt)**: build → test → deploy.
- DevOps **સંસ્કૃતિ (Culture)** છે — ફક્ત એક સાધન કે હોદ્દો નહીં.

## નિયમ
### 1. CI, CD, CD — ત્રણ જુદી વાત (ખાસ)

| | અર્થ | Production માં મૂકવું |
|---|---|---|
| **CI — Continuous Integration** | દરેક જણ **વારંવાર** કોડ ભેળવે; આપોઆપ build + test | — |
| **CD — Continuous Delivery** | હંમેશા **મૂકવા તૈયાર** | **માણસ બટન દબાવે** |
| **CD — Continuous Deployment** | test પાસ → **સીધું live** | **આપમેળે** |

### 2. Pipeline ના પગલાં
**Commit → Build → Unit test → Code scan (SAST) → Package / Docker image → Staging → Acceptance test → Production → Monitor**
- કોઈ પણ પગલું નિષ્ફળ → pipeline **અટકે** ("Fail fast").

### 3. DevOps નું અનંત ચક્ર (∞)
**Plan → Code → Build → Test → Release → Deploy → Operate → Monitor** → ફરી Plan.

| કામ | સાધન (Tool) |
|---|---|
| Plan | Jira, GitHub Issues |
| Code / SCM | **Git, GitHub, GitLab** |
| Build | Maven, Gradle, npm |
| **CI/CD** | **Jenkins** (`Jenkinsfile`), GitHub Actions, GitLab CI |
| Test | Selenium, JUnit |
| Artifact | Nexus, JFrog Artifactory, Docker Hub |
| Container | **Docker, Kubernetes** |
| **IaC** | **Terraform** (બનાવે), **Ansible** (ગોઠવે) |
| Monitor | **Prometheus, Grafana**, ELK, Nagios |

- **Jenkins** = સૌથી જાણીતું open-source **automation server**, Java માં લખેલું, હજારો plugin.

### 4. IaC — Infrastructure as Code
- સર્વર, નેટવર્ક **ફાઇલમાં લખીને** બનાવવું — હાથે ક્લિક નહીં. ફાયદો: એકસરખું, ફરી બનાવી શકાય, Git માં ઇતિહાસ.
- **Declarative** = "શું જોઈએ" (Terraform) · **Imperative** = "પગલાં" (script). **Idempotent** = 10 વાર ચલાવો તો પણ પરિણામ એક જ.

### 5. Deployment ની રીતો (Strategies)

| રીત | કેવી | ખાસિયત |
|---|---|---|
| **Rolling** | એક-એક સર્વર બદલતા જાઓ | બંધ નહીં |
| **Blue-Green** | બે સરખાં વાતાવરણ; ટ્રાફિક **એક ઝાટકે** ફેરવો | તરત પાછા (Rollback) |
| **Canary** | પહેલાં **5% લોકોને**, પછી બધાને | ઓછું જોખમ |
| **Recreate** | બંધ કરી નવું ચાલુ | થોડો સમય બંધ |
| Feature flag | કોડ live, પણ બટન બંધ | |

### 6. DORA — ઝડપ અને સ્થિરતાનાં 4 માપ
**Deployment frequency** · **Lead time for changes** · **Change failure rate** · **Recovery time (MTTR)**.

### 7. સંબંધિત શબ્દો
- **DevSecOps** = દરેક પગલે **સુરક્ષા** ("**Shift Left**" = વહેલું તપાસો) · **GitOps** = Git માં જે છે તે જ સાચી સ્થિતિ (Argo CD) · **SRE** (Google) = Operations ને સોફ્ટવેરની રીતે; **SLI → SLO → SLA**, Error budget · **MLOps** = ML મોડેલ માટે · **AIOps** = Operations માં AI · **Platform Engineering** = ટીમ માટે તૈયાર આંતરિક મંચ.
- **CALMS** = Culture, Automation, Lean, Measurement, Sharing.

## ટ્રિક
- **Delivery = દરવાજા સુધી (માણસ ખોલે); Deployment = સીધું ઘરમાં (આપમેળે).**
- **Canary = ખાણનું પંખી** — થોડાને જોખમ, બાકી સલામત. **Blue-Green = બે સ્ટેજ, લાઇટ ફેરવો.**
- **Terraform = ઘર બાંધે (Provision), Ansible = ફર્નિચર ગોઠવે (Configure).**
- "Prometheus = **માપ ભેગાં કરે**, Grafana = **ગ્રાફ બતાવે**".

## ઉદાહરણ
**ઉદાહરણ 1:** ટેસ્ટ પાસ થાય એટલે માણસ વગર live. → **Continuous Deployment**

**ઉદાહરણ 2:** નવું version પહેલાં 5% નાગરિકને બતાવ્યું. → **Canary**

**ઉદાહરણ 3:** 50 સર્વરમાં એકસરખું Nginx ગોઠવવું, agent વગર. → **Ansible**

**ઉદાહરણ 4:** Jenkins માં pipeline કઈ ફાઇલમાં લખાય? → **Jenkinsfile**

**ઉદાહરણ 5:** SLO 99.9% / મહિનો (30 દિવસ). Error budget? → 30 × 24 × 60 × 0.001 = **43.2 મિનિટ**
