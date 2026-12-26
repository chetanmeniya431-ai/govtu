---
title_gu: સોફ્ટવેર એન્જિનિયરિંગ — છેલ્લી રિવિઝન
title_en: Software Engineering — Last-minute Revision
---

દરેક પ્રકરણના મુખ્ય મુદ્દા અને ટ્રિક, એક જ પાના પર. કંઈ યાદ ન આવે તો પ્રકરણનું શીર્ષક દબાવી આખું પાનું વાંચો.

### 1. [સોફ્ટવેર એન્જિનિયરિંગના પાયા](/ta-software-eng/software-engineering-basics)
- **વિકસાવાય (Developed)**, કારખાનામાં બનતું નથી = બને (Manufactured) · **ઘસાય નહીં (Doesn't wear out)**, પણ વારંવાર ફેરફારથી **બગડે (Deteriorate)** = ઘસાય — **Bathtub curve** · મોટાભાગે ખાસ બનાવેલું (Custom), reuse વધતું જાય = ભાગ જોડીને
- SDLC ક્રમ: **"પ્લા-જ-ડિ-કો-ટે-ડિ-મે"** (Planning, જરૂરિયાત, Design, Coding, Testing, Deployment, Maintenance).
- **Verification = "Are we building the product **right**?"** (પ્રક્રિયા, દસ્તાવેજ) · **Validation = "Are we building the **right** product?"** (ગ્રાહકને જોઈતું).
- પ્રશ્ન "પાયો (bedrock)" પૂછે → **Quality focus**.

### 2. [SDLC મોડેલ (Process Models)](/ta-software-eng/sdlc-models)

| મોડેલ | રીત | ક્યારે સારું | ખામી |
|---|---|---|---|
| **Waterfall** (Royce, 1970) | એક પછી એક, પાછા ન જવાય | જરૂરિયાત **સ્પષ્ટ અને સ્થિર**, નાનું | મોડું દેખાય, ફેરફાર અઘરો |
| **V-Model** | દરેક વિકાસ તબક્કા સામે **ટેસ્ટિંગનો તબક્કો** | સુરક્ષા-મહત્વનું (મેડિકલ, વિમાન) | કડક |
| **Prototype** | પહેલાં **નમૂનો** બનાવી ગ્રાહકને બતાવો | જરૂરિયાત **અસ્પષ્ટ**, UI | નમૂનાને જ અંતિમ માની લે |
| **Incremental** | **ટુકડે-ટુકડે** કામ કરતું સોફ્ટવેર | વહેલું વાપરવું હોય | architecture પહેલેથી જોઈએ |
| **Iterative** | આખું કાચું બનાવી **વારંવાર સુધારો** | મોટું, ધીમે સમજાય એવું | — |
| **Spiral** (Barry Boehm) | ચક્રમાં: આયોજન → **Risk analysis** → બનાવો → મૂલ્યાંકન | **મોટું, જોખમી, મોંઘું** | ખર્ચાળ, risk નિષ્ણાત જોઈએ |
| **RAD** | ઝડપી, 60–90 દિવસ, તૈયાર ભાગ | ભાગમાં વહેંચી શકાય | મોટી ટીમ જોઈએ |
| **Agile** | 1–4 અઠવાડિયાના ટુકડા, ગ્રાહક સાથે | જરૂરિયાત **બદલાતી રહે** | દસ્તાવેજ ઓછા |
| **Big Bang** | કોઈ આયોજન નહીં | બહુ નાનું / પ્રયોગ | જોખમી |

- Requirement = **Acceptance testing** · System design = **System testing** · Architecture (HLD) = **Integration testing** · Module design (LLD) = **Unit testing**
- પ્રશ્નનો **એક શબ્દ** જુઓ: "**risk**" → Spiral · "**unclear requirement / નમૂનો**" → Prototype · "**well-defined, stable**" → Waterfall · "**frequently changing**" → Agile · "**testing parallel**" → V-Model · "**60–90 days**" → RAD.
- **Throwaway prototype** = બતાવીને ફેંકી દેવાનો · **Evolutionary** = તેને જ વિકસાવવો.

### 3. [જરૂરિયાત અને SRS (Requirements)](/ta-software-eng/requirements-srs)
- **Interview (મુલાકાત)** = વિગતે જાણવું; Open / Closed પ્રશ્ન · **Questionnaire / Survey** = **ઘણા** અને દૂરના લોકો · **Brainstorming** = નવા વિચાર · **JAD (Joint Application Development)** = બધા સાથે વર્કશૉપ · **Observation / Ethnography** = કર્મચારી ખરેખર કેવી રીતે કામ કરે · **Prototyping** = અસ્પષ્ટ જરૂરિયાત · **Document analysis** = જૂનાં ફોર્મ, GR, નિયમ · **Use case / Scenario** = વપરાશની વાર્તા
- **Functional = "ક્રિયાપદ"** (મોકલે, છાપે, શોધે) · **Non-functional = "વિશેષણ"** (ઝડપી, સુરક્ષિત, સહેલું) + આંકડો.
- SRS માં **"કેવી રીતે" (design)** ન લખાય, ફક્ત "**શું**".
- ઘણા લોકો + ઓછો સમય → **Questionnaire**; ઊંડી સમજ → **Interview**.

### 4. [સોફ્ટવેર આર્કિટેક્ચર અને ડિઝાઇન](/ta-software-eng/architecture-design)
- 1. **Functional** (એક જ કામ) = 1. **Data** (ફક્ત જરૂરી ડેટા) · 2. Sequential (એકનું output બીજાનું input) = 2. Stamp (આખો record) · 3. Communicational (એક જ ડેટા પર) = 3. Control (flag મોકલી વર્તન બદલે) · 4. Procedural (ક્રમ) = 4. External (બહારનું format / device) · 5. Temporal (એક જ સમયે) = 5. Common (**global** ડેટા) · 6. Logical (એક જ પ્રકારનું) = 6. **Content** (બીજાની અંદરનું બદલે) · 7. **Coincidental** (કોઈ સંબંધ નહીં) = 
- **"High Cohesion, Low Coupling" (H-C, L-C)** → અગત્યનું.
- **Functional + Data = શ્રેષ્ઠ જોડી; Coincidental + Content = ખરાબ જોડી.**
- **MVC:** "Model = માલ (ડેટા), View = દેખાવ, Controller = કંડક્ટર (બંને વચ્ચે)".
- Global variable → **Common coupling**. Flag parameter → **Control coupling**.

### 5. [પ્રોજેક્ટ મેનેજમેન્ટ (Project Management)](/ta-software-eng/project-management)
- **LOC / KLOC** = કોડની લાઇન — ભાષા પર આધાર · **Function Point (FP)** = input, output, inquiry, file, interface ની ગણતરી — **ભાષાથી સ્વતંત્ર** · **COCOMO** (Barry Boehm, 1981) = KLOC થી સૂત્ર · **Delphi** = નિષ્ણાતોનો ગુપ્ત અંદાજ, વારંવાર · Story points = Agile માં
- **PERT = Probabilistic (3 અંદાજ), CPM = Certain (1 અંદાજ).** "P-P, C-C".
- **Critical path = સૌથી લાંબો**, પણ પ્રોજેક્ટનો સમય "ઓછામાં ઓછો".
- COCOMO: ઓર્ગેનિક → **2.4, 1.05**; b વધે = પ્રોજેક્ટ અઘરો.
- CPI/SPI: "**1 થી નીચે = ખરાબ**".

### 6. [ગુણવત્તા ખાતરી (Software Quality Assurance)](/ta-software-eng/quality-assurance)

| સ્તર | નામ | ઓળખ |
|---|---|---|
| 1 | **Initial** | અવ્યવસ્થિત (Ad hoc), હીરો પર આધાર |
| 2 | **Managed** | પ્રોજેક્ટ સ્તરે આયોજન |
| 3 | **Defined** | આખી સંસ્થાનું એક ધોરણ |
| 4 | **Quantitatively Managed** | **આંકડાથી** માપે |
| 5 | **Optimizing** | સતત સુધારો |

- **QA = અટકાવ (Prevention), QC = શોધ (Detection).** "A = Avoid, C = Catch".
- CMMI: **"I-M-D-Q-O"** → Initial, Managed, Defined, Quantitatively, Optimizing.
- 27001 = **સુરક્ષા** (2-7 = "તાળું"), 9001 = **ગુણવત્તા**, 20000 = **સેવા**.
- V(G) = 1 + if/while/for ની સંખ્યા (case પણ ગણાય).

### 7. [સોફ્ટવેર ટેસ્ટિંગ (Testing)](/ta-software-eng/testing)

|  | **Black box** | **White box (Glass / Clear box)** |
|---|---|---|
| કોડ જુએ? | **ના** — ફક્ત input-output | **હા** — અંદરનો કોડ |
| કોણ | Tester | Developer |
| આધાર | SRS | કોડનું માળખું |
| રીત | **Equivalence Partitioning, Boundary Value Analysis, Decision table, State transition** | **Statement, Branch, Condition, Path coverage** |

- **S-T-ub = Top-down (T), D-river = Bottom-up** → "Stub નીચે, Driver ઉપર".
- **Black = બહારથી, White = અંદરથી.**
- Smoke = પહોળું અને છીછરું · Sanity = સાંકડું અને ઊંડું.
- "ફેરફાર પછી" → **Regression** (લગભગ દરેક વખતે).

### 8. [કન્ફિગરેશન અને વર્ઝન મેનેજમેન્ટ (SCM)](/ta-software-eng/version-configuration)
- **Baseline** = **મંજૂર થયેલું સ્થિર રૂપ**; હવે ફેરફાર ફક્ત ઔપચારિક મંજૂરીથી · **Version** = CI નું એક રૂપ · **Variant** = એક સમયે જુદું રૂપ (Windows / Linux માટે) · **Release** = **ગ્રાહકને આપેલું** version · **Build** = કોડમાંથી બનેલું ચાલતું સોફ્ટવેર · **Revision** = જૂનાને બદલતું નવું રૂપ · **CCB (Change Control Board)** = ફેરફાર મંજૂર કે નામંજૂર કરતી સમિતિ
- **Baseline = "સહી થયેલો નકશો"** — હવે ફેરફાર માટે અરજી.
- **C-VCS = Central સર્વર; D-VCS = દરેક પાસે.** SVN → C, Git → D.
- Version નંબર: **"તૂટે → Major, ઉમેરાય → Minor, સુધરે → Patch"**.
- **Version ≠ Release:** દરેક release version છે, દરેક version release નથી.

### 9. [Git અને GitHub વર્કફ્લો](/ta-software-eng/git-github)

| જગ્યા | શું | ત્યાં પહોંચાડનાર |
|---|---|---|
| **Working Directory** | તમે ફેરફાર કરો | — |
| **Staging Area (Index)** | commit માટે તૈયાર | **`git add`** |
| **Local Repository** | તમારા PC માં સચવાયું | **`git commit`** |
| **Remote Repository** | GitHub પર | **`git push`** |

- ક્રમ: **"એડ–કમિટ–પુશ"** (A-C-P). પરીક્ષામાં ઊલટો ક્રમ આપે છે.
- **fetch = ટપાલ લાવો; pull = લાવો + ખોલી ભેળવો.**
- **revert = ભૂલ પર નવું પાનું; reset = પાનું ફાડવું.** Push થઈ ગયું → **revert**.
- દરેક commit ની ઓળખ = **SHA-1 hash** (40 અક્ષર) · **HEAD** = "હાલ તમે ક્યાં છો".
- પાસવર્ડ / key ક્યારેય commit ન કરો — ભૂંસો તો પણ ઇતિહાસમાં રહે → key **બદલો**.

### 10. [સોફ્ટવેર મેન્ટેનન્સ (Maintenance)](/ta-software-eng/maintenance)

| પ્રકાર | ક્યારે | ઉદાહરણ | આશરે ભાગ |
|---|---|---|---|
| **Corrective** | **ભૂલ મળી** → સુધારો | ટોટલ ખોટું આવતું હતું | 20% |
| **Adaptive** | **બહારનું બદલાયું** (OS, કાયદો, હાર્ડવેર) | GST નો દર બદલાયો; Windows 11 | 25% |
| **Perfective** | **વધુ સારું / નવી સુવિધા** | રિપોર્ટમાં નવો filter, ઝડપ | **50%** |
| **Preventive** | **ભવિષ્યની** તકલીફ અટકાવવા | કોડ સાફ કર્યો (Refactoring), દસ્તાવેજ સુધાર્યા | 5% |

- **C-A-P-P:** "**C**orrect = ભૂલ, **A**dapt = વાતાવરણ, **P**erfect = સુંદર/નવું, **P**revent = ભવિષ્ય".
- પ્રશ્નમાં શબ્દ: "**નવો કાયદો / નવું OS**" → Adaptive · "**વપરાશકર્તાએ માગ્યું**" → Perfective · "**bug**" → Corrective · "**ભવિષ્યમાં સહેલું પડે**" → Preventive.
- "**કોડ પરથી ડિઝાઇન**" → **Reverse** (ઊલટી દિશા).

### 11. [DevOps અને CI/CD](/ta-software-eng/devops-cicd)

|  | અર્થ | Production માં મૂકવું |
|---|---|---|
| **CI — Continuous Integration** | દરેક જણ **વારંવાર** કોડ ભેળવે; આપોઆપ build + test | — |
| **CD — Continuous Delivery** | હંમેશા **મૂકવા તૈયાર** | **માણસ બટન દબાવે** |
| **CD — Continuous Deployment** | test પાસ → **સીધું live** | **આપમેળે** |

- **Delivery = દરવાજા સુધી (માણસ ખોલે); Deployment = સીધું ઘરમાં (આપમેળે).**
- **Canary = ખાણનું પંખી** — થોડાને જોખમ, બાકી સલામત. **Blue-Green = બે સ્ટેજ, લાઇટ ફેરવો.**
- **Terraform = ઘર બાંધે (Provision), Ansible = ફર્નિચર ગોઠવે (Configure).**
- "Prometheus = **માપ ભેગાં કરે**, Grafana = **ગ્રાફ બતાવે**".

### 12. [UML ડાયાગ્રામ (Use Case, Class, Sequence)](/ta-software-eng/uml-diagrams)

| સંબંધ | ચિહ્ન | ઉદાહરણ |
|---|---|---|
| **Association** | સાદી લીટી | શિક્ષક — વિદ્યાર્થી |
| **Aggregation** (નબળો has-a) | **ખાલી હીરો ◇** | વિભાગ ◇— શિક્ષક |
| **Composition** (મજબૂત has-a) | **ભરેલો હીરો ◆** | ઘર ◆— રૂમ |
| **Generalization** (is-a) | **ખાલી ત્રિકોણ △** | કાર ⟶ વાહન |
| **Realization** | તૂટક લીટી + △ | class ⇢ interface |
| **Dependency** | તૂટક લીટી + તીર | થોડો સમય વાપરે |

- **ભરેલો હીરો = "સાથે મરે" (Composition); ખાલી હીરો = "અલગ જીવે" (Aggregation).**
- **include = ફરજિયાત (I = Important), extend = વધારાનું (E = Extra).**
- પ્રશ્નમાં "**સમય / ક્રમ**" → Sequence · "**સ્થિર માળખું**" → Class · "**વપરાશકર્તાની નજરે**" → Use Case · "**સર્વર/હાર્ડવેર**" → Deployment.

### 13. [Agile અને Scrum (પાયાની સમજ)](/ta-software-eng/agile-scrum)
- **Individuals & interactions** (લોકો, વાતચીત) = Processes & tools · **Working software** (ચાલતું સોફ્ટવેર) = Comprehensive documentation · **Customer collaboration** (ગ્રાહક સાથે) = Contract negotiation · **Responding to change** (ફેરફાર) = Following a plan
- **Scrum = 3 રોલ, 5 ઘટના, 3 વસ્તુ → "3-5-3".**
- **Review = "શું બનાવ્યું?" (Product); Retrospective = "કેવી રીતે કામ કર્યું?" (Process).**
- **Product Owner = "શું", Developers = "કેવી રીતે", Scrum Master = "અડચણ દૂર".**
- Sprint ચાલુ હોય ત્યારે **Sprint Goal જોખમાય એવો ફેરફાર ન થાય**; Sprint રદ ફક્ત **Product Owner** કરી શકે.
- "WIP limit" → **Kanban**; "Pair programming" → **XP**.

### 14. [સુરક્ષિત SDLC (Secure SDLC — SSDLC)](/ta-software-eng/secure-sdlc)

|  | **SAST** | **DAST** | **IAST** | **SCA** |
|---|---|---|---|---|
| પૂરું નામ | Static Application Security Testing | Dynamic … | Interactive … | Software Composition Analysis |
| કેવી રીતે | **કોડ વાંચે**, ચલાવ્યા વગર | **ચાલતી એપ** પર બહારથી હુમલો | અંદર agent, ચાલતી વખતે | **બીજાની લાઇબ્રેરી**ની નબળાઈ |
| Box | **White box** | **Black box** | Grey | — |
| ક્યારે | **વહેલું** (coding) | મોડું (test) | test | build |
| સાધન | SonarQube, Checkmarx, Semgrep | **OWASP ZAP**, Burp Suite | Contrast | OWASP Dependency-Check, Snyk |
| ખામી | ખોટા ચેતવણી (False positive) વધુ | કોડની લાઇન ન બતાવે | ધીમું | ફક્ત જાણીતી ખામી |

- **Requirement** = સુરક્ષાની જરૂરિયાત, કાયદા (DPDP, IT Act), **Abuse case** (દુરુપયોગ કેવી રીતે?) · **Design** = **Threat Modelling (STRIDE)**, Least privilege, સુરક્ષિત architecture · **Coding** = **Secure coding** (OWASP), Code review, **SAST**, Secret scanning · **Build** = **SCA** (લાઇબ્રેરીની તપાસ), **SBOM** · **Testing** = **DAST, IAST**, Fuzzing, **VAPT** · **Deployment** = Hardening, Key management, WAF · **Maintenance** = Patch, Monitoring (SIEM), Incident response, **Bug bounty**
- **S-AST = Source જુએ (Static); D-AST = Doing — ચાલતું (Dynamic).**
- **STRIDE** ક્રમમાં: "**નામ, છેડછાડ, ના પાડવી, લીક, બંધ, ઊંચો અધિકાર**".
- "Design તબક્કે સુરક્ષા" પૂછે → **Threat Modelling**.
- વહેલી પકડાય તો સસ્તી → **Shift Left**.
