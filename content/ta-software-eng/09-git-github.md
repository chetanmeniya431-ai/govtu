---
title_gu: Git અને GitHub વર્કફ્લો
title_en: Git and GitHub Workflow
section: ta-software-eng
order: 9
marks_weight: 4
---

## આ શું છે?
- **Git (ગિટ)** = કોડના ફેરફાર સાચવતું **મફત, Distributed Version Control System**. **2005 માં લિનસ ટોર્વાલ્ડ્સ (Linus Torvalds)** એ Linux kernel માટે બનાવ્યું.
- **GitHub** = Git repository ને **ઇન્ટરનેટ પર** રાખવાની વેબસાઇટ (માલિક: **Microsoft**, 2018 થી). બીજા: GitLab, Bitbucket.
- **Git = કૅમેરા** (ફોટા પાડે), **GitHub = ઓનલાઇન આલ્બમ** (બધા જુએ).
- **Repository (Repo)** = પ્રોજેક્ટનું ફોલ્ડર + આખો ઇતિહાસ · **commit** = તે ક્ષણનો **ફોટો (Snapshot)** સંદેશ સાથે.

## નિયમ
### 1. ફાઇલની સફર — 4 જગ્યા (ખાસ)

| જગ્યા | શું | ત્યાં પહોંચાડનાર |
|---|---|---|
| **Working Directory** | તમે ફેરફાર કરો | — |
| **Staging Area (Index)** | commit માટે તૈયાર | **`git add`** |
| **Local Repository** | તમારા PC માં સચવાયું | **`git commit`** |
| **Remote Repository** | GitHub પર | **`git push`** |

<svg viewBox="0 0 330 95" width="330" height="95" role="img" aria-label="ગિટ પ્રવાહ: Working થી Staging add, Staging થી Local commit, Local થી Remote push, પાછું pull">
  <g fill="#d1fae5" stroke="#059669"><rect x="4" y="30" width="66" height="30" rx="4"/><rect x="92" y="30" width="66" height="30" rx="4"/><rect x="180" y="30" width="60" height="30" rx="4"/><rect x="262" y="30" width="62" height="30" rx="4"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="37" y="49">Working</text><text x="125" y="49">Staging</text><text x="210" y="49">Local</text><text x="293" y="49">Remote</text></g>
  <g stroke="currentColor" fill="none"><path d="M71 45 H90 M85 41 L90 45 L85 49"/><path d="M159 45 H178 M173 41 L178 45 L173 49"/><path d="M241 45 H260 M255 41 L260 45 L255 49"/><path d="M293 62 V80 H37 V62 M33 67 L37 62 L41 67"/></g>
  <g font-size="10" fill="currentColor" text-anchor="middle"><text x="81" y="24">add</text><text x="168" y="24">commit</text><text x="250" y="24">push</text><text x="165" y="92">pull = fetch + merge</text></g>
</svg>

### 2. રોજના આદેશ (Commands)

| આદેશ | કામ |
|---|---|
| `git init` | નવું repo શરૂ |
| `git clone <url>` | આખું repo **ઇતિહાસ સાથે** ઉતારો |
| `git status` | શું બદલાયું છે? |
| `git add .` | બધું staging માં |
| `git commit -m "સંદેશ"` | ફોટો પાડો |
| `git log` | ઇતિહાસ |
| `git diff` | ફરક બતાવો |
| `git push origin main` | GitHub પર મોકલો |
| **`git fetch`** | નવું લાવો પણ **ભેળવો નહીં** |
| **`git pull`** | **fetch + merge** |
| `git stash` | અધૂરું કામ બાજુ પર મૂકો |
| `git cherry-pick <id>` | બીજી branch નો **એક જ commit** અહીં લાવો |
| `.gitignore` | કઈ ફાઇલ ન લેવી (`.env`, `node_modules`) |

### 3. Branch અને Merge

```bash
git switch -c login-page  # નવી branch બનાવી તેમાં જાઓ (જૂનું: git checkout -b)
# ... ફેરફાર ...
git add . && git commit -m "Add login page"
git switch main
git merge login-page  # main માં ભેળવો
```

| | **merge** | **rebase** |
|---|---|---|
| ઇતિહાસ | **જેવો છે તેવો**, merge commit | **સીધી લીટી**, commit ફરી લખાય |
| ક્યારે | સહિયારી branch | ફક્ત પોતાની, push ન કરેલી |

- **Fast-forward merge:** main આગળ ન વધ્યું હોય → ફક્ત નિર્દેશક ખસે.
- **Merge conflict:** એક જ લાઇન બે જણે બદલી → `<<<<<<<`, `=======`, `>>>>>>>` ચિહ્ન → હાથે સુધારો → add → commit.

### 4. પાછા ફરવું (Undo)

| આદેશ | અસર |
|---|---|
| **`git revert <id>`** | **ઊલટો નવો commit** — સહિયારા repo માટે **સલામત** |
| `git reset --soft` | commit રદ, ફેરફાર **staging** માં |
| `git reset --mixed` (default) | commit રદ, ફેરફાર working માં |
| **`git reset --hard`** | બધું **ભૂંસાય** — સાવધાન |
| `git restore <file>` | ફાઇલનો ફેરફાર રદ |

### 5. GitHub Workflow (ટીમમાં)
**Fork / Branch → commit → push → Pull Request (PR) → Code Review → CI ટેસ્ટ → merge → Deploy**

| શબ્દ | અર્થ |
|---|---|
| **Fork** | બીજાના repo ની **તમારા ખાતામાં** નકલ |
| **Clone** | repo ની **તમારા PC માં** નકલ |
| **Pull Request** | "મારો ફેરફાર ભેળવો" ની વિનંતી (GitLab માં **Merge Request**) |
| **Issue** | કામ / ભૂલની નોંધ |
| **GitHub Actions** | CI/CD — `.github/workflows/*.yml` |

- **Git Flow:** main, develop, feature, release, hotfix. **GitHub Flow:** ફક્ત main + ટૂંકી feature branch.

## ટ્રિક
- ક્રમ: **"એડ–કમિટ–પુશ"** (A-C-P). પરીક્ષામાં ઊલટો ક્રમ આપે છે.
- **fetch = ટપાલ લાવો; pull = લાવો + ખોલી ભેળવો.**
- **revert = ભૂલ પર નવું પાનું; reset = પાનું ફાડવું.** Push થઈ ગયું → **revert**.
- દરેક commit ની ઓળખ = **SHA-1 hash** (40 અક્ષર) · **HEAD** = "હાલ તમે ક્યાં છો".
- પાસવર્ડ / key ક્યારેય commit ન કરો — ભૂંસો તો પણ ઇતિહાસમાં રહે → key **બદલો**.

## ઉદાહરણ
**ઉદાહરણ 1:** ફાઇલ બદલી, પણ `git commit` કહે "nothing to commit / no changes added". કેમ? → `git add` ભૂલ્યા → **Staging Area ખાલી**

**ઉદાહરણ 2:** main પર push થયેલો ખોટો commit, ટીમના બીજા લોકોએ લઈ લીધો છે. શું વાપરશો? → **`git revert`**

**ઉદાહરણ 3:** Open-source પ્રોજેક્ટમાં તમને લખવાની પરવાનગી નથી. રસ્તો? → **Fork → clone → branch → push → Pull Request**

**ઉદાહરણ 4:** `git pull` બરાબર? → **`git fetch` + `git merge`**
