---
title_en: Software Engineering — Last-minute Revision
---

The main points and tricks of every chapter on one page. If you cannot recall something, press the chapter title and read the full page.

### 1. [Software Engineering Basics](/ta-software-eng/software-engineering-basics)
- **Developed**, not made in a factory (Manufactured) · **Doesn't wear out**, but **Deteriorates** with repeated changes — **Bathtub curve** · Mostly custom-built; reuse (joining ready parts) keeps growing
- SDLC order: **"P-R-D-C-T-D-M"** (Planning, Requirements, Design, Coding, Testing, Deployment, Maintenance).
- **Verification = "Are we building the product **right**?"** (process, documents) · **Validation = "Are we building the **right** product?"** (what the customer wants).
- If the question asks for the "foundation (bedrock)" → **Quality focus**.

### 2. [SDLC Models (Process Models)](/ta-software-eng/sdlc-models)

| Model | Method | When good | Weakness |
|---|---|---|---|
| **Waterfall** (Royce, 1970) | One after another, no going back | Requirements **clear and stable**, small | Seen late, change is hard |
| **V-Model** | A **testing stage** against each development stage | Safety-critical (medical, aircraft) | Rigid |
| **Prototype** | First make a **sample** and show the customer | Requirements **unclear**, UI | Taking the sample as final |
| **Incremental** | Working software **piece by piece** | Early use is wanted | Architecture needed in advance |
| **Iterative** | Make the whole roughly and **improve again and again** | Large, understood slowly | — |
| **Spiral** (Barry Boehm) | In a cycle: planning → **Risk analysis** → build → evaluate | **Large, risky, costly** | Expensive, needs a risk expert |
| **RAD** | Fast, 60–90 days, ready parts | Can be divided into parts | Needs a large team |
| **Agile** | Pieces of 1–4 weeks, with the customer | Requirements **keep changing** | Few documents |
| **Big Bang** | No planning | Very small / trial | Risky |

- Requirement = **Acceptance testing** · System design = **System testing** · Architecture (HLD) = **Integration testing** · Module design (LLD) = **Unit testing**
- Look for **one word** in the question: "**risk**" → Spiral · "**unclear requirement / sample**" → Prototype · "**well-defined, stable**" → Waterfall · "**frequently changing**" → Agile · "**testing parallel**" → V-Model · "**60–90 days**" → RAD.
- **Throwaway prototype** = shown and thrown away · **Evolutionary** = the same one is developed.

### 3. [Requirements and SRS](/ta-software-eng/requirements-srs)
- **Interview** = to know in detail; Open / Closed questions · **Questionnaire / Survey** = **many** and distant people · **Brainstorming** = new ideas · **JAD (Joint Application Development)** = a workshop with everyone · **Observation / Ethnography** = how staff really work · **Prototyping** = unclear requirements · **Document analysis** = old forms, GRs, rules · **Use case / Scenario** = a story of use
- **Functional = "verb"** (sends, prints, searches) · **Non-functional = "adjective"** (fast, secure, easy) + a number.
- An SRS does not say **"how" (design)**, only "**what**".
- Many people + little time → **Questionnaire**; deep understanding → **Interview**.

### 4. [Software Architecture and Design](/ta-software-eng/architecture-design)
- Cohesion (best to worst) = coupling (best to worst): 1. **Functional** (one job only) = 1. **Data** (only needed data) · 2. Sequential (output of one is input of the other) = 2. Stamp (whole record) · 3. Communicational (on the same data) = 3. Control (a flag changes behaviour) · 4. Procedural (order) = 4. External (outside format / device) · 5. Temporal (at the same time) = 5. Common (**global** data) · 6. Logical (same kind) = 6. **Content** (changes the inside of another) · 7. **Coincidental** (no relation) = none
- **"High Cohesion, Low Coupling" (H-C, L-C)** → important.
- **Functional + Data = the best pair; Coincidental + Content = the worst pair.**
- **MVC:** "Model = data, View = the look, Controller = the conductor (between the two)".
- Global variable → **Common coupling**. Flag parameter → **Control coupling**.

### 5. [Project Management](/ta-software-eng/project-management)
- **LOC / KLOC** = lines of code — depends on the language · **Function Point (FP)** = count of input, output, inquiry, file, interface — **independent of language** · **COCOMO** (Barry Boehm, 1981) = formula from KLOC · **Delphi** = secret estimate of experts, repeated · Story points = in Agile
- **PERT = Probabilistic (3 estimates), CPM = Certain (1 estimate).** "P-P, C-C".
- **Critical path = the longest**, but the project's time is the "least possible".
- COCOMO: Organic → **2.4, 1.05**; b rises = a harder project.
- CPI/SPI: "**below 1 = bad**".

### 6. [Software Quality Assurance](/ta-software-eng/quality-assurance)

| Level | Name | Sign |
|---|---|---|
| 1 | **Initial** | Disorderly (Ad hoc), depends on heroes |
| 2 | **Managed** | Planning at project level |
| 3 | **Defined** | One standard for the whole organisation |
| 4 | **Quantitatively Managed** | Measures **by numbers** |
| 5 | **Optimizing** | Continuous improvement |

- **QA = Prevention, QC = Detection.** "A = Avoid, C = Catch".
- CMMI: **"I-M-D-Q-O"** → Initial, Managed, Defined, Quantitatively, Optimizing.
- 27001 = **security** (2-7 = "the lock"), 9001 = **quality**, 20000 = **service**.
- V(G) = 1 + number of if/while/for (case counts too).

### 7. [Software Testing](/ta-software-eng/testing)

|  | **Black box** | **White box (Glass / Clear box)** |
|---|---|---|
| Looks at the code? | **No** — only input-output | **Yes** — the code inside |
| Who | Tester | Developer |
| Based on | SRS | Structure of the code |
| Methods | **Equivalence Partitioning, Boundary Value Analysis, Decision table, State transition** | **Statement, Branch, Condition, Path coverage** |

- **S-T-ub = Top-down (T), D-river = Bottom-up** → "Stub below, Driver above".
- **Black = from outside, White = from inside.**
- Smoke = wide and shallow · Sanity = narrow and deep.
- "After a change" → **Regression** (almost every time).

### 8. [Configuration and Version Management (SCM)](/ta-software-eng/version-configuration)
- **Baseline** = an **approved, fixed form**; now change only with formal approval · **Version** = one form of a CI · **Variant** = a different form at the same time (for Windows / Linux) · **Release** = a version **given to the customer** · **Build** = running software made from code · **Revision** = a new form that replaces the old · **CCB (Change Control Board)** = the committee that approves or refuses changes
- **Baseline = "a signed map"** — now apply for a change.
- **C-VCS = Central server; D-VCS = with everyone.** SVN → C, Git → D.
- Version number: **"breaks → Major, added → Minor, fixed → Patch"**.
- **Version ≠ Release:** every release is a version, not every version is a release.

### 9. [Git and GitHub Workflow](/ta-software-eng/git-github)

| Place | What | What takes it there |
|---|---|---|
| **Working Directory** | You make changes | — |
| **Staging Area (Index)** | Ready for commit | **`git add`** |
| **Local Repository** | Saved on your PC | **`git commit`** |
| **Remote Repository** | On GitHub | **`git push`** |

- Order: **"Add–Commit–Push"** (A-C-P). The exam gives the reverse order.
- **fetch = bring the post; pull = bring + open and merge.**
- **revert = a new page over the mistake; reset = tearing the page.** Already pushed → **revert**.
- Identity of each commit = **SHA-1 hash** (40 characters) · **HEAD** = "where you are now".
- Never commit a password / key — it stays in the history even if deleted → **change** the key.

### 10. [Software Maintenance](/ta-software-eng/maintenance)

| Type | When | Example | About how much |
|---|---|---|---|
| **Corrective** | **A bug was found** → fix | The total came wrong | 20% |
| **Adaptive** | **Something outside changed** (OS, law, hardware) | GST rate changed; Windows 11 | 25% |
| **Perfective** | **Better / new feature** | A new filter in the report, speed | **50%** |
| **Preventive** | To stop **future** trouble | Cleaned the code (Refactoring), corrected documents | 5% |

- **C-A-P-P:** "**C**orrect = bug, **A**dapt = surroundings, **P**erfect = nicer/new, **P**revent = future".
- Words in the question: "**new law / new OS**" → Adaptive · "**the user asked for it**" → Perfective · "**bug**" → Corrective · "**easier in future**" → Preventive.
- "**Design from code**" → **Reverse** (opposite direction).

### 11. [DevOps and CI/CD](/ta-software-eng/devops-cicd)

|  | Meaning | Putting in Production |
|---|---|---|
| **CI — Continuous Integration** | Everyone merges code **often**; automatic build + test | — |
| **CD — Continuous Delivery** | Always **ready to release** | **A person presses the button** |
| **CD — Continuous Deployment** | test passed → **straight to live** | **Automatic** |

- **Delivery = to the door (a person opens); Deployment = straight into the house (automatic).**
- **Canary = the bird in the mine** — risk for a few, the rest are safe. **Blue-Green = two stages, turn the light.**
- **Terraform = builds the house (Provision), Ansible = arranges the furniture (Configure).**
- "Prometheus = **collects measures**, Grafana = **shows graphs**".

### 12. [UML Diagrams (Use Case, Class, Sequence)](/ta-software-eng/uml-diagrams)

| Relation | Sign | Example |
|---|---|---|
| **Association** | Plain line | Teacher — Student |
| **Aggregation** (weak has-a) | **Empty diamond ◇** | Department ◇— Teacher |
| **Composition** (strong has-a) | **Filled diamond ◆** | House ◆— Room |
| **Generalization** (is-a) | **Empty triangle △** | Car ⟶ Vehicle |
| **Realization** | Dashed line + △ | class ⇢ interface |
| **Dependency** | Dashed line + arrow | Uses for a short time |

- **Filled diamond = "die together" (Composition); empty diamond = "live apart" (Aggregation).**
- **include = compulsory (I = Important), extend = additional (E = Extra).**
- In the question "**time / order**" → Sequence · "**fixed structure**" → Class · "**in the user's eyes**" → Use Case · "**server/hardware**" → Deployment.

### 13. [Agile and Scrum (basic understanding)](/ta-software-eng/agile-scrum)
- (left valued more than right) **Individuals & interactions** = Processes & tools · **Working software** = Comprehensive documentation · **Customer collaboration** = Contract negotiation · **Responding to change** = Following a plan
- **Scrum = 3 roles, 5 events, 3 artifacts → "3-5-3".**
- **Review = "what was made?" (Product); Retrospective = "how did we work?" (Process).**
- **Product Owner = "what", Developers = "how", Scrum Master = "removes obstacles".**
- During a Sprint **no change that endangers the Sprint Goal**; only the **Product Owner** can cancel a Sprint.
- "WIP limit" → **Kanban**; "Pair programming" → **XP**.

### 14. [Secure SDLC (SSDLC)](/ta-software-eng/secure-sdlc)

|  | **SAST** | **DAST** | **IAST** | **SCA** |
|---|---|---|---|---|
| Full name | Static Application Security Testing | Dynamic … | Interactive … | Software Composition Analysis |
| How | **Reads the code**, without running | Attacks a **running app** from outside | An agent inside, while running | Weakness of **others' libraries** |
| Box | **White box** | **Black box** | Grey | — |
| When | **Early** (coding) | Late (test) | test | build |
| Tools | SonarQube, Checkmarx, Semgrep | **OWASP ZAP**, Burp Suite | Contrast | OWASP Dependency-Check, Snyk |
| Weakness | More false alarms (False positive) | Does not show the line of code | Slow | Only known weaknesses |

- **Requirement** = security needs, laws (DPDP, IT Act), **Abuse case** (how can it be misused?) · **Design** = **Threat Modelling (STRIDE)**, Least privilege, secure architecture · **Coding** = **Secure coding** (OWASP), Code review, **SAST**, Secret scanning · **Build** = **SCA** (checking libraries), **SBOM** · **Testing** = **DAST, IAST**, Fuzzing, **VAPT** · **Deployment** = Hardening, Key management, WAF · **Maintenance** = Patch, Monitoring (SIEM), Incident response, **Bug bounty**
- **S-AST = looks at the Source (Static); D-AST = Doing — running (Dynamic).**
- **STRIDE** in order: "**false name, tampering, denying, leak, shutdown, higher rights**".
- "Security at the design stage" → **Threat Modelling**.
- Caught early is cheap → **Shift Left**.
