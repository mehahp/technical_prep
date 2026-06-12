# SQL for Data Science Interviews

SQL is often the **highest-weighted technical round for DS roles** — sometimes more than
Python. The good news: it maps directly onto how you already think about data.

## Tier 1 — Must be automatic

```sql
-- Logical execution order (different from written order!):
-- FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT

SELECT department, AVG(salary) AS avg_salary, COUNT(*) AS n
FROM employees
WHERE hire_date >= '2024-01-01'      -- filters ROWS (before grouping)
GROUP BY department
HAVING COUNT(*) >= 5                 -- filters GROUPS (after grouping)
ORDER BY avg_salary DESC
LIMIT 10;
```

**Joins** — know the difference cold, and know what happens to row counts:
- `INNER JOIN` — only matches on both sides.
- `LEFT JOIN` — all left rows; NULLs where right side is missing.
  - "Find customers with NO orders" = LEFT JOIN + `WHERE o.id IS NULL` (anti-join — a favorite).
- `SELF JOIN` — table joined to itself ("employees and their managers", "pairs of users").
- One-to-many joins **duplicate rows** — that's why your counts look wrong. Aggregate
  before or after deliberately.

**NULL traps:** `NULL = NULL` is not true — use `IS NULL`. `COUNT(*)` counts rows;
`COUNT(col)` skips NULLs. NULLs silently drop out of `WHERE col != 'x'`.

## Tier 2 — Window functions (this is where DS interviews are won)

A window function computes over a set of related rows **without collapsing them** —
like `groupby().transform()` instead of `groupby().agg()` in pandas.

```sql
-- Top earner per department (THE most common interview question)
SELECT * FROM (
    SELECT e.*,
           ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC) AS rk
    FROM employees e
) t
WHERE rk = 1;

-- ROW_NUMBER vs RANK vs DENSE_RANK on ties (salaries 100, 100, 90):
--   ROW_NUMBER: 1,2,3   RANK: 1,1,3   DENSE_RANK: 1,1,2

-- LAG/LEAD: compare to previous/next row (day-over-day change, retention)
SELECT user_id, login_date,
       LAG(login_date) OVER (PARTITION BY user_id ORDER BY login_date) AS prev_login
FROM logins;

-- Rolling window — the SQL TWIN of your hit-counter question:
-- "rolling 7-day count of events"
SELECT event_date,
       COUNT(*) OVER (ORDER BY event_date
                      RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW) AS rolling_7d
FROM events;

-- Running total / cumulative sum
SUM(amount) OVER (ORDER BY order_date) AS running_total
```

## Tier 3 — Structure for hard questions

```sql
-- CTEs: name your intermediate steps (write these instead of nested subqueries)
WITH daily AS (
    SELECT user_id, DATE(ts) AS d, COUNT(*) AS events
    FROM logs GROUP BY user_id, DATE(ts)
),
active AS (
    SELECT user_id FROM daily GROUP BY user_id HAVING COUNT(*) >= 7
)
SELECT d.* FROM daily d JOIN active a USING (user_id);

-- CASE WHEN: conditional logic / manual pivots
SELECT SUM(CASE WHEN device = 'mobile' THEN 1 ELSE 0 END) * 1.0 / COUNT(*) AS mobile_share
FROM sessions;
```

## Classic interview question shapes (be able to do each in <10 min)

1. Second-highest salary (without LIMIT/OFFSET, then with).
2. Top-N per group (ROW_NUMBER + PARTITION BY).
3. Users active on consecutive days (LAG or self-join on date arithmetic).
4. Month-over-month growth rate (LAG + percent change).
5. Customers who never ordered (LEFT JOIN ... IS NULL).
6. Retention: % of users who returned within 7 days of signup.
7. Rolling 7-day average of a daily metric.
8. Deduplicate keeping the most recent row per key.
9. Cumulative share / running total reaching 50% (median via window functions).
10. Conversion funnel across event tables.

## Practice plan

- **LeetCode SQL 50** (free study plan) — do all 50, in order. ~2/day for 3.5 weeks,
  or compress into Week 10.
- Then **StrataScratch** or **DataLemur** (free tiers) for real FAANG DS questions.
- Say your query plan out loud before typing, same as coding rounds:
  "I'll aggregate per user first in a CTE, then join back and rank."
