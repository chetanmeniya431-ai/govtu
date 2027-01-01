# GSSSB Prelim Tutor — Sub-project CLAUDE.md

## What this product does
A short tutorial website in Gujarati for the GSSSB Class-3 Combined Prelim exam
(Notice 468/2026-27, copy in `docs/source/GSSSB_202627_468.pdf`).
It covers only the fixed-syllabus sections: Reasoning, Maths, English and Gujarati.
That is 120 of the 150 marks. General Awareness was skipped at first; a short GK section (`content/gk/`)
was added on user request on 2026-12-18 (see section 7 of the topic list).
Each topic should take 10–15 minutes to read. No calculator is allowed in the exam,
so mental-maths tricks are a core part of the site.

This is a personal project, approved by the admin on 2026-12-01.
It is tracked in Nirmantra as opportunity/project slug `gsssb-prelim-tutor`.

## The exam (from the notice, section 21)
| Section | Marks |
|---|---|
| Reasoning | 60 |
| Quantitative Aptitude (Maths) | 30 |
| General Awareness & Current Affairs | 30 (short GK section) |
| English | 15 |
| Gujarati | 15 |

- 150 MCQs, 1 mark each, 120 minutes.
- Each wrong answer costs 0.25 marks.
- At least 40% needed. Top 7× the posts go to the Main exam.
- The notice gives no detailed Prelim syllabus. Topics below follow the usual GSSSB pattern.

## Tech stack (fixed — do not change)
- Backend: Laravel (PHP 8.3)
- Database: MySQL 8.0
- Frontend: Laravel Blade + Livewire + Tailwind CSS + Vite
- Runtime: Docker (docker-compose)

## Assigned ports
- APP_PORT: 8014
- DB_PORT:  33074

## Docker setup
Follows the standard Nirmantra docker-compose template.
Quick start:
  cp .env.example .env && docker compose up -d
  docker compose exec app php artisan key:generate
  docker compose exec app php artisan migrate --seed

## Content rules (most important)
- **Language:** Gujarati first. Put the English term in brackets the first time,
  e.g. "ટકાવારી (Percentage)". English grammar pages explain in Gujarati, examples in English.
- **Beginner level (user decision 2026-12-15):** the reader may not know any basic word (અપૂર્ણાંક, પ્રાકૃતિક સંખ્યા, n, %).
  Every page starts with "આ શું છે?" that explains, in everyday Gujarati with a daily-life example, every term the
  page uses — before any formula. Each formula is shown first with a tiny example the reader can check by hand.
  Each section has a `00-basics` glossary page ("શરૂઆત — … મૂળ શબ્દો"): maths, reasoning, english, gujarati
  (applied to all four sections on 2026-12-16).
- **Short.** Every topic page has exactly this shape (after "આ શું છે?"):
  1. નિયમ / સૂત્ર (Rule / formula) — 2 to 5 lines.
  2. ટ્રિક (Trick) — the shortcut. Add a small diagram (inline SVG) when it helps:
     direction, blood relation, Venn, seating, clock, dice.
  3. Solved examples (usually 2, only where really needed) — step by step, mental maths only.
  No practice MCQs on topic pages (user decision 2026-12-01: keep tutorials as short as possible).
  Practice happens only in the mock tests. Old practice MCQs are kept in `docs/practice-mcqs-backup.yaml`.
- No long paragraphs. No history or theory the exam does not test.
- Every maths step must be doable in the head or with short rough work.
- All questions are written fresh. Never copy questions from coaching sites or books.

## Content storage
- One Markdown file per topic in `content/{section}/{nn}-{topic-slug}.md`
  with front matter: `title_gu`, `title_en`, `section`, `order`, `marks_weight`.
- MCQ format (used by mock papers): fenced `mcq` block (YAML list: question, options, answer (A–D), reason).
- Mock papers: `mocks/mock-NN.md`, front matter `title`, `minutes`; each MCQ also has
  `section` and `topic` (`section/slug`, used to link wrong answers to the topic page).
- After editing content run `docker compose exec app php artisan tutor:import` (seeder does the same).
- The app renders Markdown to Blade pages. Adding a topic = adding a file. No code change.

## Features (MVP scope)
1. **Section and topic pages** — sidebar with the 5 sections, topic list, page per topic.
2. **Speed-calculation cheat sheet** — one printable page (see section 1 below).
3. ~~Practice MCQs on topic pages~~ — removed on user request (2026-12-01); mocks only.
4. **Mock test mode** — timed 120-question test from `mocks/`, −0.25 marking,
   result per section, and a link from each wrong answer to its topic page.
   Screen like the computer-based exam (user request 2026-12-31): one tab per section (any section, any time; TA Part B = one
   tab "કમ્પ્યુટર" with all 120, user decision), one question at a time,
   question palette with 5 states, mark for review, summary before submit. No site menu during a test (`focus` layout).
   Pause / resume (user request 2027-01-01): `paused_at` on the attempt; one button beside the clock, no separate
   pause screen (user decision). The clock stands still on the server, resume moves `started_at`; no answering while paused.
   Time over (user request 2027-01-01): no automatic submit. The result of that moment is kept (`timeout_score`, `timeout_results`), the reader
   may go on without a clock, and the result page shows both results.
   The result page lists every question in paper order with all options: right answer green, the reader's wrong answer red;
   filter buttons બધા / ખોટા / સાચા / ખાલી (user request 2027-01-01).
   The test list shows only the last result of a test; `/mock/{slug}/results` lists all of them (user request 2027-01-01).
   A question starting with "(ઉપરનો ફકરો)" or "(Passage above)" gets its passage repeated; any other question must stand alone.
5. **Last-minute revision** (user decision 2026-12-17, replaced the "mark for revision" list) — `/revision/{section}`
   renders `content/revision-{maths,reasoning,english,gujarati,gk}.md`: every topic of the section in a few lines
   (key formulas, rules, tricks), each heading linking to its topic page. Update it when a topic page changes.

## Topic list

### Speed tricks (no separate section)
Decision 2026-12-01: there is no separate speed section. Each calculation / reasoning trick sits at the end of the
"ટ્રિક" part of the chapter it helps, under "ઝડપી ગણતરી ટ્રિક" / "ઝડપી ટ્રિક":
divisibility + unit digit → maths/number-system · multiplication, decimals, 9-check, approximation → maths/simplification ·
squares, square/cube roots → maths/roots-surds · fraction ↔ percent → maths/percentage ·
series patterns + primes → reasoning/number-series · alphabet positions → reasoning/letter-series (+ coding) ·
clock / calendar shortcuts → reasoning/clock, reasoning/calendar. The printable `content/cheat-sheet.md` stays.

### 2. ગણિત (Maths — 30 marks)
Number system, LCM/HCF, simplification (BODMAS), square and cube roots,
percentage, profit-loss-discount, simple and compound interest, ratio-proportion,
partnership, average, ages, mixture and alligation, time and work, pipes and cisterns,
speed-time-distance, trains, boats and streams, mensuration 2D and 3D,
data interpretation (table, bar, pie), basic algebra, arithmetic progression.

### 3. તાર્કિક કસોટી (Reasoning — 60 marks)
Number series, letter series, analogy, odd one out, coding-decoding, blood relations,
direction sense, ranking and order, seating arrangement (line and circle), puzzles,
syllogism, statement-conclusion / assumption, Venn diagram, calendar, clock, dice and cube,
symbol / maths operations, missing number, mirror and water image, paper folding and cutting,
counting figures, embedded figures, data sufficiency.

### 4. English (15 marks)
Tenses, articles, prepositions, active-passive voice, direct-indirect speech,
synonyms / antonyms, one-word substitution, idioms and phrases, error spotting,
fill in the blanks, spelling, pronouns and adverbs, degree of comparison, joining sentences,
jumbled sentences, reading comprehension. (Added after the real-paper check, see `coverage/`.)

### 5. ગુજરાતી વ્યાકરણ (Gujarati — 15 marks)
સંધિ, સમાસ, અલંકાર, છંદ, જોડણી, રૂઢિપ્રયોગ, કહેવત, શબ્દસમૂહ માટે એક શબ્દ,
સમાનાર્થી / વિરોધી શબ્દ, વાક્યના પ્રકાર, વિભક્તિ, કૃદંત,
કર્તરિ-કર્મણિ-ભાવે-પ્રેરક પ્રયોગ, વાક્યશુદ્ધિ, ગદ્યાર્થગ્રહણ, વહીવટી પારિભાષિક શબ્દો (ગુજરાતી ↔ English).

### 7. સામાન્ય જ્ઞાન (GK — 30 marks, added 2026-12-18)
Only the most-asked facts, as short tables: Gujarat history, culture, geography; Indian history,
constitution, geography; economy and schemes; general science and space; computer basics;
sports / awards / important days; current affairs (`11-vartaman-pravaho`, state as of Dec 2026 —
refresh it before each exam, verify every fact from 2+ sources). Mock papers have no GK questions yet.

### 6. પરીક્ષા વ્યૂહરચના (Exam strategy)
Time plan per section, order to attack sections, when to guess under −0.25
(guess only when at least 1 option is ruled out), common traps.

## Second exam: Technical Assistant, Class-3 (Advt 456/2026-27, added 2026-12-26)
Separate section, slug `ta`, home page `/exam/ta`. Notice: `docs/source/GSSSB_202627_456.pdf` (detailed syllabus = Annexure-I).
- 210 MCQs, 180 minutes, −0.25. Part A 90 (Reasoning 30, Maths 30, Constitution 10, Current affairs 10, Comprehension 10),
  Part B 120 (technical). **40% needed in each part separately.**
- Content: `content/ta-*/` (19 folders), `content/revision-ta-*.md`, papers `mocks/mock-ta-NN.md` (front matter `exam: ta`).
  Old prelim pages were copied and extended; the prelim pages themselves are not changed by TA work.
- `content/ta-syllabus.yaml` maps every notice line to its pages and to words that must appear there. Shown at
  `/exam/ta/syllabus`; checked by `tests/Feature/TaSyllabusTest.php`. Update it when a page is renamed or added.
- **TA tests (user request 2026-12-31):** 25 full papers `mock-ta-01…25` (`scope: full`, 210 Q, 180 min) and 25 Reasoning + Maths tests
  `mock-ta-rm-01…25` (`scope: section`, 60 Q, 50 min; every question type comes at least 3 times). Each exam has its own test page
  `/exam/{exam}/mock`; the prelim papers stay separate. An MCQ can have an optional `figure` (inline SVG).
- Papers 06–25 and all `rm` tests are **generated: do not edit them by hand.** In `scripts/mockgen/` change the generators (`reasoning*.py`,
  `maths*.py`, `tech.py`) or the texts in `facts/`, then run `python3 assemble.py && python3 full_papers.py`, and check with `gen_check.py`,
  `check_c.py` (runs the C code), `check_facts.py` (facts against the site) and `check_papers.py` (solves the fact questions again).
  Facts of one group that also fit each other go in `facts/clash.list`. Refresh `facts/current-affairs.txt` before the exam.
- Exams, parts and sections are set in `config/tutor.php`. Fact sources: `docs/ta-sources.md`.
- `content/ta-formulas.md` = one short page with only formulas and "what to use" for TA maths and reasoning (`/exam/ta/formulas`, user request
  2026-12-30). Topics without a formula are left out; no repeated tricks, nothing that follows from a main formula.
- Refresh `ta-current-affairs`, `ta-it-initiatives` and `ta-ict-trends` before the exam (state as of Dec 2026).
- **Part B in two languages (user decision 2026-12-29):** all 13 Part B sections and their revision pages also exist in English
  in `content-en/`, with the same file names as `content/` (front matter only `title_en`). One ગુજરાતી | English switch changes the
  whole part (cookie `read_lang`, `app/Support/Lang.php`, `'bilingual' => true` in `config/tutor.php`). Part A, the prelim exam and
  the mock papers stay Gujarati. When a Part B page changes, change both files; `tests/Feature/LanguageTest.php` checks that every
  page has an English version with the same structure and no Gujarati left in it.

## Quality loop (run after the first full draft, then repeat)
1. Write a new mock paper in `mocks/mock-NN.md`: 120 MCQs in GSSSB style
   (Reasoning 60, Maths 30, English 15, Gujarati 15), with answers.
2. Solve every question using ONLY the site content.
3. Record each question in `coverage/coverage-NN.md`: covered / partly / not covered,
   plus the topic page it maps to and any trick that was missing.
4. Fix gaps: add missing tricks, cut anything not used. Keep pages short.
5. Repeat with a new mock paper. Stop when 2 mock papers in a row are 100% covered.
6. If the admin adds real old GSSSB papers to `docs/source/`, use them for the check too.

## Synthetic data plan
No real user data. The seeder creates one demo user and loads all topic and mock
files from `content/` and `mocks/`. All questions are original.

## Design
Inherits Nirmantra design system. Accent colour: **emerald**.
- Font: Inter for English, plus **Noto Sans Gujarati** (Google Fonts, OFL licence) for Gujarati.
- Mobile first: students read on phones. Sidebar becomes a hamburger menu.
- Cheat sheet page must print cleanly on A4.

## Quality checklist
- [x] Cold start works with docker compose up only (entrypoint creates .env + key, migrates, seeds)
- [x] Works end-to-end on seeded content (`php artisan test`: 5 feature tests)
- [x] No hard-coded credentials or localhost in code (DB defaults only in docker-compose, as in the Nirmantra template)
- [x] .env.example documents every variable
- [ ] Manually tested for edge cases (long Gujarati text, small phone screens)
- [x] All assets properly licensed (Inter + Noto Sans Gujarati, OFL, self-hosted via @fontsource)
- [x] Every topic in the list above has a page in the required shape (88 pages: rule, trick, examples)
- [x] 2 mock papers in a row fully covered (mock-15 + mock-16, 120 Q each; see `coverage/README.md`)
