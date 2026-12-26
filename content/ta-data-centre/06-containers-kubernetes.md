---
title_gu: કન્ટેનર, Kubernetes, Prometheus અને Grafana
title_en: Containers, Kubernetes Orchestration, Prometheus and Grafana
section: ta-data-centre
order: 6
marks_weight: 5
---

## આ શું છે?
- **Container** = એપ + લાઇબ્રેરીનો હળવો ડબ્બો (OS નહીં). થોડાં container હાથે સંભાળાય, પણ **હજારો** થાય ત્યારે?
- **Container Orchestration (ઑર્કેસ્ટ્રેશન)** = ઘણાં container ને **આપમેળે** ચલાવવાં, વધારવાં, બગડે તો ફરી ચાલુ કરવાં — ઑર્કેસ્ટ્રાનો **સંચાલક (Conductor)**.
- **Kubernetes (K8s)** = સૌથી જાણીતું orchestration. ગ્રીક શબ્દ = **"સુકાની"**. **Google** એ બનાવ્યું (2014), હાલ **CNCF** પાસે. "K8s" = K + 8 અક્ષર + s.
- **Prometheus** = માપ **ભેગાં** કરે; **Grafana** = તેને **ગ્રાફમાં** બતાવે.

## નિયમ
### 1. Virtualization vs Containerization (ગુજરાતી સિલેબસમાં નામથી)

| | **Virtualization (VM)** | **Containerization** |
|---|---|---|
| શું વહેંચાય | **Hardware** | **OS kernel** |
| અંદર | પૂરું Guest OS | એપ + લાઇબ્રેરી |
| કદ | **GB** | **MB** |
| શરૂ | મિનિટ | **સેકન્ડ** |
| અલગતા | **મજબૂત** (હાર્ડવેર સ્તર) | ઓછી (process સ્તર) |
| OS | જુદા-જુદા (Windows + Linux) | **સરખો kernel** |
| સંભાળ | Hypervisor | Docker / containerd |
| સાધન | ESXi, Hyper-V | Docker, **Kubernetes** |
| ક્યારે | જુદા OS, કડક અલગતા, જૂની એપ | Microservices, ઝડપી scaling |

- બંને **સાથે** પણ વપરાય: VM ની અંદર container.

### 2. Kubernetes ના ભાગ (ખાસ)

| | ભાગ | કામ |
|---|---|---|
| **Control Plane** | **API Server** | બધાનો **દરવાજો** (`kubectl` અહીં વાત કરે) |
| (મગજ) | **etcd** | બધી સ્થિતિનો **key-value ડેટાબેઝ** |
| | **Scheduler** | નવું Pod **કયા node** પર |
| | **Controller Manager** | જોઈતી સ્થિતિ **જાળવે** |
| **Worker Node** | **kubelet** | node નો મેનેજર |
| (હાથ) | **kube-proxy** | નેટવર્ક નિયમ |
| | **Container runtime** | containerd, CRI-O |

| Object | અર્થ |
|---|---|
| **Pod** | **સૌથી નાનું એકમ** — 1 કે વધુ container, એક IP |
| **ReplicaSet** | "હંમેશા 3 નકલ" |
| **Deployment** | ReplicaSet + **Rolling update, Rollback** |
| **Service** | Pod બદલાય તો પણ **કાયમી સરનામું** — ClusterIP, NodePort, LoadBalancer |
| **Ingress** | બહારથી HTTP રસ્તો (domain → service) |
| **ConfigMap / Secret** | સેટિંગ / પાસવર્ડ |
| **PersistentVolume** | કાયમી સંગ્રહ |
| **Namespace** | વિભાગ |
| **DaemonSet / StatefulSet** | દરેક node પર એક / ડેટાબેઝ |
| **HPA** | ભાર વધે → Pod આપમેળે વધે |

- ફાયદા: **Self-healing** (બગડ્યું → ફરી શરૂ), **Auto-scaling**, **Rolling update**, **Load balancing**, Service discovery. **Declarative:** "3 નકલ જોઈએ" લખો (YAML), કેવી રીતે તે K8s જાણે.
- `kubectl get pods`, `kubectl apply -f app.yaml`, `kubectl scale deployment web --replicas=5`.
- બીજા: **Docker Swarm** (સાદું), **OpenShift** (Red Hat), **Nomad**; cloud: **EKS, AKS, GKE**. **Helm** = K8s નું package manager.

### 3. Prometheus અને Grafana (ગુજરાતી સિલેબસમાં નામથી)

| | **Prometheus** | **Grafana** |
|---|---|---|
| કામ | માપ (**Metrics**) **ભેગાં કરે, સાચવે** | **Dashboard** બતાવે |
| ડેટા | **Time-series** ડેટાબેઝ | પોતે સાચવે નહીં — ઘણા સ્રોતમાંથી વાંચે |
| ખાસ | **Pull** model (`/metrics` પોતે લેવા જાય) | Prometheus, MySQL, Loki … સાથે જોડાય |
| ભાષા | **PromQL** | — |
| ચેતવણી | **Alertmanager** | Alert પણ |
| શરૂઆત | SoundCloud, 2012; CNCF નો **બીજો** પ્રોજેક્ટ (K8s પછી) | 2014 |

- **Exporter** = જે માપ આપે (node_exporter — CPU, RAM).
- **Observability ના 3 સ્તંભ:** **Metrics** (આંકડા — Prometheus), **Logs** (લખાણ — ELK/Loki), **Traces** (વિનંતીની સફર — Jaeger).

## ટ્રિક
- **Pod = સૌથી નાનું** (Container નહીં!) — સીધો પ્રશ્ન.
- **etcd = યાદશક્તિ, Scheduler = જગ્યા ફાળવનાર, kubelet = node નો મેનેજર.**
- **P = Pull + PromQL; G = Graph.**
- "**જોઈતી સ્થિતિ જાળવે**" → Controller / Declarative.

## ઉદાહરણ
**ઉદાહરણ 1:** 3 નકલ માગી, એક Pod બંધ થયું; થોડી સેકન્ડમાં નવું આવ્યું. કયો ગુણ? → **Self-healing** (ReplicaSet)

**ઉદાહરણ 2:** K8s ની બધી માહિતી ક્યાં સચવાય? → **etcd**

**ઉદાહરણ 3:** CPU 90% થાય ત્યારે ગ્રાફમાં લાલ અને ઈમેલ. કયાં સાધન? → **Prometheus + Grafana + Alertmanager**

**ઉદાહરણ 4:** Windows અને Linux બંને એપ એક મશીન પર કડક અલગ. VM કે container? → **VM**
