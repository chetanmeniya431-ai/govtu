---
title_gu: કન્ફિગરેશન અને વર્ઝન મેનેજમેન્ટ (SCM)
title_en: Configuration and Version Management
section: ta-software-eng
order: 8
marks_weight: 3
---

## આ શું છે?
- સોફ્ટવેર **સતત બદલાય**. "કાલે ચાલતું હતું, આજે કોણે શું બદલ્યું?" — આ પ્રશ્નનો જવાબ રાખવો = **Configuration Management**.
- **SCM (Software Configuration Management)** = સોફ્ટવેરના બધા ભાગના **ફેરફારને ઓળખવા, નિયંત્રિત કરવા, નોંધવા અને તપાસવા**.
- **Version Management** = SCM નો એક ભાગ — ફાઇલનાં **જૂનાં-નવાં રૂપ (Versions)** સાચવવાં. "આખરી", "આખરી-2", "આખરી-ખરેખર" ફાઇલોની ઝંઝટનો ઉકેલ.
- **CI (Configuration Item)** = જે ચીજનો હિસાબ રખાય: કોડ, SRS, ડિઝાઇન, ટેસ્ટ કેસ, ડેટાબેઝ script.

## નિયમ
### 1. SCM ની 5 પ્રવૃત્તિ

| # | પ્રવૃત્તિ | કામ |
|---|---|---|
| 1 | **Identification** | કઈ ચીજ CI છે, તેનું નામ-નંબર |
| 2 | **Version control** | દરેક રૂપ સાચવવું |
| 3 | **Change control** | ફેરફારની **મંજૂરી** |
| 4 | **Configuration audit** | ખરેખર નક્કી કરેલું જ થયું? |
| 5 | **Status accounting (Reporting)** | કોણે, ક્યારે, શું બદલ્યું તેનો અહેવાલ |

### 2. મુખ્ય શબ્દો

| શબ્દ | અર્થ |
|---|---|
| **Baseline** | **મંજૂર થયેલું સ્થિર રૂપ**; હવે ફેરફાર ફક્ત ઔપચારિક મંજૂરીથી |
| **Version** | CI નું એક રૂપ |
| **Variant** | એક સમયે જુદું રૂપ (Windows / Linux માટે) |
| **Release** | **ગ્રાહકને આપેલું** version |
| **Build** | કોડમાંથી બનેલું ચાલતું સોફ્ટવેર |
| **Revision** | જૂનાને બદલતું નવું રૂપ |
| **CCB (Change Control Board)** | ફેરફાર મંજૂર કે નામંજૂર કરતી સમિતિ |

- **ફેરફારની સફર:** Change Request (CR) → અસરનું વિશ્લેષણ (Impact analysis) → **CCB મંજૂરી** → ફેરફાર → ટેસ્ટ → નવી Baseline.

### 3. Version Control System (VCS) ના પ્રકાર

| | **Local** | **Centralized (CVCS)** | **Distributed (DVCS)** |
|---|---|---|---|
| ઇતિહાસ ક્યાં | એક PC | **એક સર્વર** | **દરેક પાસે પૂરો** |
| ઇન્ટરનેટ વગર commit? | હા | **ના** | **હા** |
| સર્વર બગડે તો | — | કામ અટકે | બીજા પાસે આખી નકલ |
| ઉદાહરણ | RCS | **SVN, CVS** | **Git, Mercurial** |

### 4. Semantic Versioning — `MAJOR.MINOR.PATCH`

| ભાગ | ક્યારે વધે | 2.4.1 પછી |
|---|---|---|
| **MAJOR** | જૂનું **તૂટે** એવો ફેરફાર (Breaking change) | **3.0.0** |
| **MINOR** | નવી સુવિધા, જૂનું ચાલે | **2.5.0** |
| **PATCH** | ફક્ત ભૂલ સુધારી | **2.4.2** |

- મોટો ભાગ વધે → તેની **જમણી બાજુ 0**. `1.0.0-beta` = હજી પાકું નહીં (Pre-release).

### 5. Branch અને Merge (ટૂંકમાં)
- **Trunk / Main** = મુખ્ય રસ્તો · **Branch** = અલગ રસ્તે પ્રયોગ · **Merge** = પાછા ભેગા કરવા · **Conflict** = એક જ લાઇન બંનેએ બદલી.
- **Check-out** = ફાઇલ કામ માટે લેવી · **Check-in** = બદલીને પાછી મૂકવી.

### 6. System Configuration (સર્વર માટે)
- **Configuration Management tools:** **Ansible** (agent વગર, YAML), **Puppet**, **Chef**, SaltStack — 100 સર્વર એકસરખા રાખે. **CMDB** = બધી IT ચીજ અને તેના સંબંધનો ડેટાબેઝ (ITIL).

## ટ્રિક
- **Baseline = "સહી થયેલો નકશો"** — હવે ફેરફાર માટે અરજી.
- **C-VCS = Central સર્વર; D-VCS = દરેક પાસે.** SVN → C, Git → D.
- Version નંબર: **"તૂટે → Major, ઉમેરાય → Minor, સુધરે → Patch"**.
- **Version ≠ Release:** દરેક release version છે, દરેક version release નથી.

## ઉદાહરણ
**ઉદાહરણ 1:** API 1.8.3 છે. જૂની એપ તૂટે એવો ફેરફાર કર્યો. નવું version? → **2.0.0**

**ઉદાહરણ 2:** SRS પર ગ્રાહકે સહી કરી. હવે ફેરફાર CCB વગર નહીં. SRS શું બન્યું? → **Baseline**

**ઉદાહરણ 3:** ટ્રેનમાં ઇન્ટરનેટ વગર commit કરવું છે. કયું VCS? → **Distributed (Git)**

**ઉદાહરણ 4:** કોણે કયો ફેરફાર ક્યારે કર્યો તેનો અહેવાલ કઈ પ્રવૃત્તિ? → **Status accounting**
