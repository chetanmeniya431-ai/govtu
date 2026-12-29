---
title_en: Configuration and Version Management
---

## What is it?
- Software **keeps changing**. "It worked yesterday; who changed what today?" — keeping the answer to this = **Configuration Management**.
- **SCM (Software Configuration Management)** = **identifying, controlling, recording and checking changes** in all parts of the software.
- **Version Management** = one part of SCM — keeping the **old and new forms (Versions)** of files. It solves the mess of "final", "final-2" and "really-final" files.
- **CI (Configuration Item)** = a thing that is tracked: code, SRS, design, test case, database script.

## Rules
### 1. The 5 activities of SCM

| # | Activity | What it does |
|---|---|---|
| 1 | **Identification** | Which thing is a CI, its name and number |
| 2 | **Version control** | Keep every version |
| 3 | **Change control** | **Approval** of changes |
| 4 | **Configuration audit** | Was exactly what was decided done? |
| 5 | **Status accounting (Reporting)** | A report of who changed what and when |

### 2. Main terms

| Term | Meaning |
|---|---|
| **Baseline** | An **approved, stable version**; changes now only by formal approval |
| **Version** | One form of a CI |
| **Variant** | A different form at the same time (for Windows / Linux) |
| **Release** | A version **given to the customer** |
| **Build** | Running software made from the code |
| **Revision** | A new form that replaces the old |
| **CCB (Change Control Board)** | The committee that approves or rejects changes |

- **Journey of a change:** Change Request (CR) → Impact analysis → **CCB approval** → change → test → new Baseline.

### 3. Types of Version Control System (VCS)

| | **Local** | **Centralized (CVCS)** | **Distributed (DVCS)** |
|---|---|---|---|
| Where is the history | One PC | **One server** | **Everyone has all of it** |
| Commit without internet? | Yes | **No** | **Yes** |
| If the server fails | — | Work stops | Others have a full copy |
| Examples | RCS | **SVN, CVS** | **Git, Mercurial** |

### 4. Semantic Versioning — `MAJOR.MINOR.PATCH`

| Part | When it goes up | After 2.4.1 |
|---|---|---|
| **MAJOR** | A change that **breaks** the old (Breaking change) | **3.0.0** |
| **MINOR** | New feature, old still works | **2.5.0** |
| **PATCH** | Only an error fixed | **2.4.2** |

- When a bigger part goes up → the parts to its **right become 0**. `1.0.0-beta` = not final yet (Pre-release).

### 5. Branch and Merge (in short)
- **Trunk / Main** = the main road · **Branch** = an experiment on a separate road · **Merge** = joining them back · **Conflict** = both changed the same line.
- **Check-out** = taking a file to work on · **Check-in** = putting it back after changes.

### 6. System Configuration (for servers)
- **Configuration Management tools:** **Ansible** (no agent, YAML), **Puppet**, **Chef**, SaltStack — keep 100 servers identical. **CMDB** = a database of all IT items and how they are related (ITIL).

## Tricks
- **Baseline = "a signed plan"** — now you must apply for a change.
- **C-VCS = Central server; D-VCS = with everyone.** SVN → C, Git → D.
- Version numbers: **"breaks → Major, adds → Minor, fixes → Patch"**.
- **Version ≠ Release:** every release is a version, but not every version is a release.

## Examples
**Example 1:** An API is at 1.8.3. A change that breaks old apps is made. New version? → **2.0.0**

**Example 2:** The customer signed the SRS. Now no change without the CCB. What has the SRS become? → **Baseline**

**Example 3:** You want to commit in a train without internet. Which VCS? → **Distributed (Git)**

**Example 4:** The report of who made which change and when is which activity? → **Status accounting**
