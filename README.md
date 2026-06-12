# Technical Interview Prep — Master Gameplan

**Who this is for:** A statistician/data scientist with a strong math background and minimal
coding experience, preparing for FAANG-style technical interviews (Data Science / ML / analytics
roles, with enough software fundamentals to survive a coding round).

**The core diagnosis:** In your last interview, the *logic* was there — the gap was **syntax
fluency**: the ability to translate a correct mental model into running code under time pressure.
That is a trainable, mechanical skill. This curriculum attacks it directly.

---

## Repository Map

| Folder | What lives there |
|---|---|
| `00_python_fundamentals/` | Syntax bootcamp — the muscle-memory layer |
| `01_data_structures/` | Notes + implementations of every core data structure |
| `02_algorithms/` | Algorithm patterns (the ~15 patterns that cover 90% of questions) |
| `03_problems/` | Solved problems, organized by pattern, including **the hit counter** |
| `04_sql/` | SQL concepts and practice (heavily weighted in DS interviews) |
| `05_stats_ml/` | Statistics, probability, and ML interview questions (your home turf — make it a weapon) |
| `06_interview_skills/` | How to talk through a problem, mock interview scripts, behavioral prep |
| `PROGRESS.md` | Your tracking log — update it every session |

---

## The 12-Week Curriculum

> **Time budget:** ~10 hours/week (90 min/day, 6 days/week). Consistency beats intensity.
> If you have less time, stretch the phases — do not skip them.

### Phase 1 — Syntax Fluency (Weeks 1–3)
*Goal: never again lose an interview to syntax.*

- **Week 1: Python mechanics.** Variables, lists, dicts, sets, strings, loops, functions,
  slicing. Work through `00_python_fundamentals/01_syntax_drills.md`. Type every example
  by hand — no copy-paste. Do each drill until you can write it from memory.
- **Week 2: Idiomatic Python.** Comprehensions, `enumerate`/`zip`, sorting with keys,
  `collections` (Counter, defaultdict, deque), string methods. These are the 20% of Python
  that solve 80% of interview problems.
- **Week 3: Translation drills.** Take 15 problems you can already solve *in your head*
  (FizzBuzz-tier, then LeetCode Easy) and practice ONLY the typing. Time yourself.
  Re-solve the same problem 3 days later from a blank file. Speed of correct typing is the metric.

**Exit test:** Solve 5 LeetCode Easy problems in 60 minutes total, all passing, no references.

### Phase 2 — Data Structures (Weeks 4–6)
*Goal: know what every structure costs and when to reach for it.*

- **Week 4:** Arrays, strings, hash maps, sets. Big-O of every operation
  (`01_data_structures/big_o_cheatsheet.md`). Hash maps alone solve ~30% of interview questions.
- **Week 5:** Stacks, queues, deques, linked lists, heaps.
- **Week 6:** Trees (binary, BST), basic graphs, tries (recognition-level only).

Each week: read the notes file, implement the structure once from scratch, then solve
4–6 Easy problems that use it.

**Exit test:** For any structure, state insert/lookup/delete costs cold, and implement
a stack, queue, and binary-tree traversal from a blank file.

### Phase 3 — Algorithm Patterns (Weeks 7–9)
*Goal: stop seeing 2,000 problems; start seeing ~15 patterns.*

Work through `02_algorithms/patterns.md` in this order (frequency-ordered for DS roles):

- **Week 7:** Two pointers, **sliding window** (← your hit-counter question), hash-map
  counting, prefix sums.
- **Week 8:** Binary search, sorting-based problems, stack patterns, BFS/DFS on trees.
- **Week 9:** BFS/DFS on graphs, basic recursion/backtracking, intro dynamic programming
  (1-D only — DP is rare in DS interviews; don't over-invest).

Per pattern: read the template, solve 1 Easy + 2 Mediums. ~30 problems total this phase.

**Exit test:** Given a new Medium problem, correctly name the pattern within 3 minutes,
80% of the time.

### Phase 4 — SQL + Stats Sharpening (Weeks 10–11, run in parallel with light coding)

- **SQL (Week 10):** `04_sql/` — joins, GROUP BY/HAVING, window functions
  (ROW_NUMBER, LAG/LEAD, rolling aggregates — note: *rolling time windows again!*),
  CTEs, self-joins. Practice on LeetCode SQL 50 or StrataScratch.
- **Stats/ML (Week 11):** `05_stats_ml/` — you know the material; practice *saying it
  out loud in 2 minutes*. p-values, A/B testing, regression assumptions, bias-variance,
  common ML algorithms at intuition level.
- Keep solving 3–4 coding problems/week so Phase 1–3 skills don't decay.

### Phase 5 — Interview Simulation (Week 12 → ongoing)

- 2–3 full mock interviews/week: 45 minutes, timer on, talking out loud, in a bare
  editor (no autocomplete, no running code until "done").
- Use `06_interview_skills/mock_interview_protocol.md`.
- Free/cheap mock options: Pramp (free peer mocks), interviewing.io, or a friend reading
  questions from `03_problems/`.
- Redo **the hit counter problem** from scratch, cold, talking out loud. When you can
  nail it in 20 minutes, you have closed the loop on the last interview.

---

## The Daily Session Structure (90 minutes)

1. **Warm-up (10 min):** Re-type yesterday's solution from memory.
2. **New material (40 min):** Notes + one new concept or pattern.
3. **Problem solving (35 min):** 1–2 problems. Always: restate → example → brute force →
   optimize → code → test by hand. Say it out loud even when alone.
4. **Log it (5 min):** Update `PROGRESS.md`. Note what slowed you down.

## Rules That Make This Work

1. **Type everything.** Reading code is not learning code. Your gap is mechanical.
2. **Spaced repetition on problems.** Re-solve every problem at +3 days and +2 weeks.
   A problem isn't "done" until you've solved it cold twice.
3. **Talk out loud, always.** The interview skill is narrating while typing. Practice
   them together from day one.
4. **Struggle 25 minutes before looking at a solution.** Then close the solution and
   write it yourself from memory. Never paste.
5. **Easy → Medium only.** Hards are not asked in DS interviews often enough to matter.
6. **Lean into your strengths.** Stats/probability rounds are where you *win* offers.
   Coding rounds just need to be *passed*.

## Honest Calibration

- FAANG DS coding bars are real but lower than SWE bars: typically 1–2 LeetCode
  Easy/Medium + heavy SQL + stats/ML + product sense.
- 12 weeks of consistent work takes "can't execute syntax" → "comfortable on
  Easy/Medium" — that clears the DS coding bar at most companies.
- Referrals help but are not the only door: cold applications, recruiter outreach on
  LinkedIn, and hiring events all work, and **you can re-apply to Apple after ~6–12
  months.** A rejection is not a ban. Many people get in on attempt 2 or 3.
