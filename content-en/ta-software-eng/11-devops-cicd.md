---
title_en: DevOps and CI/CD
---

## What is it?
- Earlier the **Development team** wrote the code and handed it to the **Operations team** saying "now it is your job"; when it broke, each blamed the other.
- **DevOps = Development + Operations** — both **together**, with Automation, release small changes quickly and safely.
- **CI/CD Pipeline** = a **conveyor belt that runs by itself** after code is written: build → test → deploy.
- DevOps is a **Culture** — not just a tool or a job title.

## Rules
### 1. CI, CD, CD — three different things (important)

| | Meaning | Putting into Production |
|---|---|---|
| **CI — Continuous Integration** | Everyone merges code **often**; automatic build + test | — |
| **CD — Continuous Delivery** | Always **ready to release** | **A person presses the button** |
| **CD — Continuous Deployment** | Tests pass → **straight to live** | **Automatic** |

### 2. Pipeline steps
**Commit → Build → Unit test → Code scan (SAST) → Package / Docker image → Staging → Acceptance test → Production → Monitor**
- If any step fails → the pipeline **stops** ("Fail fast").

### 3. The endless DevOps loop (∞)
**Plan → Code → Build → Test → Release → Deploy → Operate → Monitor** → Plan again.

| Job | Tool |
|---|---|
| Plan | Jira, GitHub Issues |
| Code / SCM | **Git, GitHub, GitLab** |
| Build | Maven, Gradle, npm |
| **CI/CD** | **Jenkins** (`Jenkinsfile`), GitHub Actions, GitLab CI |
| Test | Selenium, JUnit |
| Artifact | Nexus, JFrog Artifactory, Docker Hub |
| Container | **Docker, Kubernetes** |
| **IaC** | **Terraform** (creates), **Ansible** (sets up) |
| Monitor | **Prometheus, Grafana**, ELK, Nagios |

- **Jenkins** = the best-known open-source **automation server**, written in Java, with thousands of plugins.

### 4. IaC — Infrastructure as Code
- Creating servers and networks **by writing files** — not by clicking by hand. Benefits: identical, can be rebuilt, history in Git.
- **Declarative** = "what is wanted" (Terraform) · **Imperative** = "the steps" (script). **Idempotent** = run it 10 times and the result is the same.

### 5. Deployment strategies

| Method | How | Feature |
|---|---|---|
| **Rolling** | Replace servers one by one | No downtime |
| **Blue-Green** | Two identical environments; switch traffic **in one go** | Instant Rollback |
| **Canary** | First to **5% of people**, then to all | Low risk |
| **Recreate** | Stop and start the new one | Down for a while |
| Feature flag | Code is live, but the switch is off | |

### 6. DORA — 4 measures of speed and stability
**Deployment frequency** · **Lead time for changes** · **Change failure rate** · **Recovery time (MTTR)**.

### 7. Related terms
- **DevSecOps** = **security** at every step ("**Shift Left**" = check early) · **GitOps** = what is in Git is the true state (Argo CD) · **SRE** (Google) = Operations done the software way; **SLI → SLO → SLA**, Error budget · **MLOps** = for ML models · **AIOps** = AI in Operations · **Platform Engineering** = a ready internal platform for teams.
- **CALMS** = Culture, Automation, Lean, Measurement, Sharing.

## Tricks
- **Delivery = up to the door (a person opens it); Deployment = straight into the house (automatic).**
- **Canary = the bird in the mine** — risk for a few, the rest are safe. **Blue-Green = two stages, just turn the light.**
- **Terraform = builds the house (Provision), Ansible = arranges the furniture (Configure).**
- "Prometheus = **collects the measures**, Grafana = **shows the graphs**".

## Examples
**Example 1:** Once the tests pass it goes live without a person. → **Continuous Deployment**

**Example 2:** The new version was first shown to 5% of citizens. → **Canary**

**Example 3:** To set up the same Nginx on 50 servers, without an agent. → **Ansible**

**Example 4:** In Jenkins, which file holds the pipeline? → **Jenkinsfile**

**Example 5:** SLO 99.9% / month (30 days). Error budget? → 30 × 24 × 60 × 0.001 = **43.2 minutes**
