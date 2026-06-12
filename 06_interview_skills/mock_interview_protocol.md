# Interview Performance — Protocol & Scripts

The interview is a performance with a known structure. You don't have to improvise —
you rehearse the structure until it's automatic, which frees your brain for the problem.

## The 6-step loop for ANY coding question (UMPIRE-style)

1. **Understand (2–3 min).** Restate the problem in your own words. Ask about edge
   cases: empty input? duplicates? sorted? size limits? negative numbers?
   *Script: "Let me make sure I understand: given X, return Y. Can I assume...?"*
2. **Match (1–2 min).** Name the pattern out loud.
   *Script: "Trailing window over ordered events — this smells like sliding window / queue."*
3. **Plan (3–5 min).** State brute force + its complexity FIRST. Then improve.
   *Script: "Naively I could ___ in O(n²). The bottleneck is ___, which a hashmap/window fixes."*
   **Do not start typing until the interviewer agrees with the plan.** This is the
   single highest-leverage habit: it converts the interview from a typing test into
   a conversation, and it lets them redirect you before you burn 20 minutes.
4. **Implement (15–20 min).** Narrate as you type — what each block is for, not
   every keystroke. Stuck on syntax? Say: "I'd use a deque here — let me write the
   logic and double-check the exact method name after." Pseudocode-then-refine is fine.
5. **Review (3–5 min).** Trace one small example through your code, line by line,
   out loud, BEFORE saying "done." Check: empty input, single element, boundaries.
6. **Evaluate (1 min).** State time and space complexity unprompted.

## Reframing the last interview

In the Apple interview you reportedly did steps 1–3 well — the logic was there. The
failure was isolated to step 4, which is precisely the most mechanical, most trainable
step. This curriculum's Phase 1 exists to make step 4 boring.

## Mock interview format (Phase 5, 2–3×/week)

- 45-minute timer. Bare editor — autocomplete off, no running code until you declare done.
- Talk out loud the entire time, even alone. Record yourself once a week; watch it
  (painful, extremely effective).
- Score yourself after, 1–5 on each: understood the problem / named the pattern /
  stated brute force / working code / handled edge cases / stated complexity / spoke
  clearly throughout. Log in `PROGRESS.md`.
- Sources of mock problems: re-do problems from `03_problems/` cold, the LeetCode
  lists in `02_algorithms/patterns.md`, Pramp (free peer mocks), interviewing.io.

## When you get stuck (it WILL happen — plan for it)

- Stuck on approach → solve a tiny example by hand and watch what your brain does;
  narrate it. The algorithm is usually hiding in your manual process.
- Stuck on syntax → write the line in pseudocode, mark it `# TODO check syntax`, move on.
  A complete solution with one fuzzy line beats a perfect half-solution.
- Truly blocked → "Here's what I know, here's where I'm stuck — can I get a nudge?"
  Asking for a hint and then USING it well is scored positively at most companies.
- Out of time → state the remaining plan in plain English. Finishing the *design*
  matters even if the code isn't complete.

## Behavioral round (don't skip — it's a real gate at FAANG)

Prepare 6 stories in STAR form (Situation, Task, Action, Result — 2 min each), drawn
from school, research, work, or projects:
1. A hard technical problem you solved
2. A conflict or disagreement and how you handled it
3. A failure and what you changed afterward ← (the Apple interview itself, told well —
   "I diagnosed the gap, built a 12-week curriculum, and here's what I can do now" —
   is a *great* answer)
4. Leading or influencing without authority
5. A time you used data to change a decision
6. Why this company / why this role

Amazon especially: map each story to 2–3 Leadership Principles in advance.
