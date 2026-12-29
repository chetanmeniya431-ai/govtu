---
title_en: Git and GitHub Workflow
---

## What is it?
- **Git** = a **free, Distributed Version Control System** that keeps changes in code. Made in **2005 by Linus Torvalds** for the Linux kernel.
- **GitHub** = a website to keep a Git repository **on the internet** (owner: **Microsoft**, since 2018). Others: GitLab, Bitbucket.
- **Git = a camera** (takes photos), **GitHub = an online album** (everyone sees).
- **Repository (Repo)** = the project folder + full history · **commit** = a **photo (Snapshot)** of that moment with a message.

## Rules
### 1. Journey of a file — 4 places (important)

| Place | What | What takes it there |
|---|---|---|
| **Working Directory** | You make changes | — |
| **Staging Area (Index)** | Ready for commit | **`git add`** |
| **Local Repository** | Saved in your PC | **`git commit`** |
| **Remote Repository** | On GitHub | **`git push`** |

<svg viewBox="0 0 330 95" width="330" height="95" role="img" aria-label="Git flow: Working to Staging by add, Staging to Local by commit, Local to Remote by push, back by pull">
  <g fill="#d1fae5" stroke="#059669"><rect x="4" y="30" width="66" height="30" rx="4"/><rect x="92" y="30" width="66" height="30" rx="4"/><rect x="180" y="30" width="60" height="30" rx="4"/><rect x="262" y="30" width="62" height="30" rx="4"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="37" y="49">Working</text><text x="125" y="49">Staging</text><text x="210" y="49">Local</text><text x="293" y="49">Remote</text></g>
  <g stroke="currentColor" fill="none"><path d="M71 45 H90 M85 41 L90 45 L85 49"/><path d="M159 45 H178 M173 41 L178 45 L173 49"/><path d="M241 45 H260 M255 41 L260 45 L255 49"/><path d="M293 62 V80 H37 V62 M33 67 L37 62 L41 67"/></g>
  <g font-size="10" fill="currentColor" text-anchor="middle"><text x="81" y="24">add</text><text x="168" y="24">commit</text><text x="250" y="24">push</text><text x="165" y="92">pull = fetch + merge</text></g>
</svg>

### 2. Daily commands

| Command | What it does |
|---|---|
| `git init` | Start a new repo |
| `git clone <url>` | Download a whole repo **with its history** |
| `git status` | What has changed? |
| `git add .` | Everything to staging |
| `git commit -m "message"` | Take the photo |
| `git log` | History |
| `git diff` | Show the difference |
| `git push origin main` | Send to GitHub |
| **`git fetch`** | Bring new changes but **do not merge** |
| **`git pull`** | **fetch + merge** |
| `git stash` | Put unfinished work aside |
| `git cherry-pick <id>` | Bring **just one commit** of another branch here |
| `.gitignore` | Files not to take (`.env`, `node_modules`) |

### 3. Branch and Merge

```bash
git switch -c login-page  # make a new branch and go to it (older: git checkout -b)
# ... changes ...
git add . && git commit -m "Add login page"
git switch main
git merge login-page  # merge into main
```

| | **merge** | **rebase** |
|---|---|---|
| History | **As it is**, with a merge commit | **A straight line**, commits are rewritten |
| When | Shared branch | Only your own, not yet pushed |

- **Fast-forward merge:** if main has not moved ahead → only the pointer moves.
- **Merge conflict:** two people changed the same line → `<<<<<<<`, `=======`, `>>>>>>>` marks → fix by hand → add → commit.

### 4. Going back (Undo)

| Command | Effect |
|---|---|
| **`git revert <id>`** | **A new, opposite commit** — **safe** for a shared repo |
| `git reset --soft` | Commit cancelled, changes stay in **staging** |
| `git reset --mixed` (default) | Commit cancelled, changes stay in working |
| **`git reset --hard`** | Everything is **erased** — careful |
| `git restore <file>` | Cancel the change in a file |

### 5. GitHub Workflow (in a team)
**Fork / Branch → commit → push → Pull Request (PR) → Code Review → CI test → merge → Deploy**

| Term | Meaning |
|---|---|
| **Fork** | A copy of someone's repo **in your account** |
| **Clone** | A copy of a repo **in your PC** |
| **Pull Request** | A request to "merge my change" (**Merge Request** in GitLab) |
| **Issue** | A note of work / an error |
| **GitHub Actions** | CI/CD — `.github/workflows/*.yml` |

- **Git Flow:** main, develop, feature, release, hotfix. **GitHub Flow:** only main + short feature branches.

## Tricks
- Order: **"add–commit–push"** (A-C-P). The exam gives it in the wrong order.
- **fetch = bring the post; pull = bring it + open and merge.**
- **revert = a new page over the mistake; reset = tearing the page out.** Already pushed → **revert**.
- Identity of each commit = **SHA-1 hash** (40 characters) · **HEAD** = "where you are now".
- Never commit a password / key — even if deleted it stays in the history → **change** the key.

## Examples
**Example 1:** You changed a file, but `git commit` says "nothing to commit / no changes added". Why? → you forgot `git add` → the **Staging Area is empty**

**Example 2:** A wrong commit was pushed to main and others in the team already have it. What will you use? → **`git revert`**

**Example 3:** You have no write permission in an open-source project. The way? → **Fork → clone → branch → push → Pull Request**

**Example 4:** `git pull` equals? → **`git fetch` + `git merge`**
