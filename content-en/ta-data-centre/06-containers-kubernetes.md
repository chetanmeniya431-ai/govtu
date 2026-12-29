---
title_en: Containers, Kubernetes Orchestration, Prometheus and Grafana
---

## What is it?
- **Container** = a light box of app + libraries (no OS). A few containers can be handled by hand, but what about **thousands**?
- **Container Orchestration** = running many containers **automatically**, increasing them, restarting those that fail — the **Conductor** of an orchestra.
- **Kubernetes (K8s)** = the best-known orchestration. A Greek word = **"helmsman"**. Made by **Google** (2014), now with **CNCF**. "K8s" = K + 8 letters + s.
- **Prometheus** = **collects** measures; **Grafana** = shows them **in graphs**.

## Rules
### 1. Virtualization vs Containerization (named in the Gujarati syllabus)

| | **Virtualization (VM)** | **Containerization** |
|---|---|---|
| What is shared | **Hardware** | **OS kernel** |
| Inside | Full Guest OS | App + libraries |
| Size | **GB** | **MB** |
| Start | Minutes | **Seconds** |
| Separation | **Strong** (hardware level) | Less (process level) |
| OS | Different ones (Windows + Linux) | **Same kernel** |
| Managed by | Hypervisor | Docker / containerd |
| Tools | ESXi, Hyper-V | Docker, **Kubernetes** |
| When | Different OS, strict separation, old apps | Microservices, quick scaling |

- Both are also used **together**: containers inside a VM.

### 2. Parts of Kubernetes (important)

| | Part | What it does |
|---|---|---|
| **Control Plane** | **API Server** | The **door** for all (`kubectl` talks here) |
| (brain) | **etcd** | **key-value database** of the whole state |
| | **Scheduler** | **On which node** a new Pod goes |
| | **Controller Manager** | **Keeps** the wanted state |
| **Worker Node** | **kubelet** | Manager of the node |
| (hands) | **kube-proxy** | Network rules |
| | **Container runtime** | containerd, CRI-O |

| Object | Meaning |
|---|---|
| **Pod** | **The smallest unit** — 1 or more containers, one IP |
| **ReplicaSet** | "Always 3 copies" |
| **Deployment** | ReplicaSet + **Rolling update, Rollback** |
| **Service** | A **permanent address** even if Pods change — ClusterIP, NodePort, LoadBalancer |
| **Ingress** | HTTP path from outside (domain → service) |
| **ConfigMap / Secret** | Settings / passwords |
| **PersistentVolume** | Permanent storage |
| **Namespace** | A division |
| **DaemonSet / StatefulSet** | One on every node / databases |
| **HPA** | More load → more Pods automatically |

- Benefits: **Self-healing** (failed → restarted), **Auto-scaling**, **Rolling update**, **Load balancing**, Service discovery. **Declarative:** write "I want 3 copies" (YAML); K8s knows how.
- `kubectl get pods`, `kubectl apply -f app.yaml`, `kubectl scale deployment web --replicas=5`.
- Others: **Docker Swarm** (simple), **OpenShift** (Red Hat), **Nomad**; cloud: **EKS, AKS, GKE**. **Helm** = the package manager of K8s.

### 3. Prometheus and Grafana (named in the Gujarati syllabus)

| | **Prometheus** | **Grafana** |
|---|---|---|
| Job | **Collects and keeps** measures (**Metrics**) | Shows a **Dashboard** |
| Data | **Time-series** database | Does not store itself — reads from many sources |
| Special | **Pull** model (goes to `/metrics` to take them) | Joins with Prometheus, MySQL, Loki … |
| Language | **PromQL** | — |
| Warnings | **Alertmanager** | Alerts too |
| Began | SoundCloud, 2012; the **second** project of CNCF (after K8s) | 2014 |

- **Exporter** = the one that gives measures (node_exporter — CPU, RAM).
- **3 pillars of Observability:** **Metrics** (figures — Prometheus), **Logs** (text — ELK/Loki), **Traces** (journey of a request — Jaeger).

## Tricks
- **Pod = the smallest** (not the Container!) — a direct question.
- **etcd = memory, Scheduler = gives the place, kubelet = manager of the node.**
- **P = Pull + PromQL; G = Graph.**
- "**Keeps the wanted state**" → Controller / Declarative.

## Examples
**Example 1:** 3 copies were asked, one Pod stopped; a new one came in a few seconds. Which quality? → **Self-healing** (ReplicaSet)

**Example 2:** Where is all the information of K8s kept? → **etcd**

**Example 3:** Red in the graph and an email when CPU is 90%. Which tools? → **Prometheus + Grafana + Alertmanager**

**Example 4:** Windows and Linux apps strictly separate on one machine. VM or container? → **VM**
