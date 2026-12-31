# Quality loop summary

| Mock | Scope | Questions | Fully covered | Result |
|---|---|---|---|---|
| 01 | Speed tricks | 30 | 23 | 77% → 7 fixes |
| 02 | Speed tricks | 20 | 17 | 85% → 3 fixes |
| 03 | Speed tricks | 20 | 18 | 90% → 2 fixes |
| 04 | Speed tricks (edge cases) | 20 | 13 | 65% → 7 fixes |
| 05 | Speed tricks | 20 | 17 | 85% → 3 fixes |
| 06 | Speed tricks | 20 | 20 | 100% |
| 07 | Speed tricks | 20 | 19 | 95% → 1 fix |
| 08 | Speed tricks | 20 | 20 | 100% |
| 09 | Speed tricks | 20 | 20 | 100% ✔ (speed loop done) |
| 10 | Full Prelim | 120 | 116 | 96.7% → 4 fixes |
| 11 | Full Prelim | 120 | 120 | 100% |
| 12 | Full Prelim | 120 | 116 | 96.7% → 4 fixes |
| 13 | Full Prelim | 120 | 116 | 96.7% → 4 fixes |
| 14 | Full Prelim | 120 | 117 | 97.5% → 3 fixes + vocab tables widened |
| 15 | Full Prelim | 120 | 120 | 100% |
| 16 | Full Prelim | 120 | 120 | 100% ✔ (stop rule met) |

## Technical Assistant (Advt 456/2026-27) — full papers, Part A 90 + Part B 120

| Mock | Questions | Covered on first pass | Result |
|---|---|---|---|
| TA 01 | 210 | 209 | 99.5% → fixed |
| TA 02 | 210 | 208 | 99.0% → fixed |
| TA 03 | 210 | 206 | 98.1% → fixed |
| TA 04 | 210 | 206 | 98.1% → fixed |
| TA 05 | 210 | 204 | 97.1% → fixed |

- TA 06–25 and the 25 Reasoning + Maths tests (2026-12-31) are generated from the site's own facts and rules, so they are **not** a coverage check.
- **Stop rule not met:** no two TA papers in a row were 100% on the first pass. Every gap found was fixed afterwards.
- The gaps in papers 04 and 05 were mostly question types in Reasoning and Maths, not missing syllabus lines.
- Every line of Annexure-I has a page (`content/ta-syllabus.yaml`, checked by `tests/Feature/TaSyllabusTest.php`).
- No real old paper for this post was found, so there is no independent check yet.

Real paper checks:
- real-01 (GSSSB Junior Clerk, Advt. 996/2021-22): 43% in scope before fixes → 97% after (not independent).

Limits (be honest):
- All mock papers were written by the same author as the site, so coverage can be biased.
  Real old GSSSB papers in `docs/source/` should be used for the next check (CLAUDE.md, Quality loop step 6).
- Vocabulary topics (idioms, proverbs, one-word, synonyms) are open-ended in the real exam; the tables hold the most-asked items only.
