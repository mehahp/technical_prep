# The Hit Counter — "Count increments within a 5-minute window"

This is the question from the Apple interview. It's a known classic: **LeetCode 362,
Design Hit Counter** (asked at Apple, Google, Amazon, Dropbox). You are in good company —
this question fails experienced engineers regularly because it *looks* simple and isn't.

Solving it here, completely, is how we close that loop.

## The Problem

Design a counter that supports two operations:

- `hit(timestamp)` — record an increment at the given time (seconds).
- `get_hits(timestamp)` — return how many hits occurred in the **past 5 minutes**
  (300 seconds), i.e. in the window `(timestamp - 300, timestamp]`.

Timestamps arrive in non-decreasing order.

## The Statistician's Way In

You already have the right mental model: this is a **rolling window count** — the same
thing as a moving average in a time series, except you're counting events instead of
averaging values. The whole problem is: *how do I efficiently forget data that has
aged out of the window?*

## Approach 1 — Brute force: store every timestamp

Keep a list of all hit timestamps. To count, scan and count those within 300 seconds.

- `hit`: O(1). `get_hits`: O(n) over ALL history. Memory: unbounded.
- **Say this first in an interview.** A stated brute force is worth more than an
  unstated optimal idea. Then improve it.

## Approach 2 — Queue (deque): evict old hits as you go

Key insight: timestamps arrive in order, so old hits leave the window **in order** —
first-in, first-out. That word pattern = **queue**.

- On `hit`: append the timestamp.
- On `get_hits`: pop from the front while the front is older than `timestamp - 300`.
  What remains is exactly the window. Return its length.
- Each hit is appended once and removed once → **amortized O(1)** per operation.
- Memory: O(hits in window) — fine usually, but what if there are 10M hits/second?
  That's the interviewer's natural follow-up, which leads to...

## Approach 3 — Fixed buckets: O(1) time AND O(1) memory

Keep **300 buckets**, one per second of the window. Bucket index = `timestamp % 300`.
Each bucket stores `(its_timestamp, count)`. If the stored timestamp is stale,
the bucket's data is from an old cycle — reset it.

- `hit`: O(1). `get_hits`: O(300) = O(1). Memory: exactly 300 slots, forever.
- This is the answer that gets the "strong hire." The `%` trick (a circular buffer)
  is worth internalizing — it shows up in rate limiters, monitoring systems, and
  streaming aggregations everywhere.

## The Interview Script (what to say out loud)

1. "Let me restate: rolling count of events in a trailing 300-second window,
   timestamps non-decreasing. Can `get_hits` be called at a time with no hit? (yes)"
2. "Brute force: store all timestamps, scan on query — O(n) query, unbounded memory."
3. "Better: since hits expire in arrival order, a queue lets me evict from the front —
   amortized O(1), memory proportional to the window's hit count."
4. "If hit volume is huge, 300 fixed per-second buckets with `timestamp % 300`
   gives O(1) time and constant memory, trading per-hit granularity I don't need."
5. Code Approach 2 or 3 (ask the interviewer which they'd like), then trace through
   a small example by hand: hits at t=1,2,3, query at t=4, query at t=301 → answer 3 then 2.

## Run it

```bash
python hit_counter.py   # runs the built-in tests for all three approaches
```

## Re-solve schedule (spaced repetition)

- [ ] Solved with notes open
- [ ] Solved cold, +3 days
- [ ] Solved cold + talking out loud, +2 weeks
- [ ] Solved in a 20-minute timed mock

## Related problems to cement the pattern

- LC 933 — Number of Recent Calls (this problem's Easy twin — do it first)
- LC 346 — Moving Average from Data Stream (literally a statistics concept)
- LC 239 — Sliding Window Maximum (Medium/Hard stretch goal)
- SQL version: rolling 7-day counts with window functions (see `04_sql/`)
