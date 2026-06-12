# Big-O Cheatsheet — Know These Cold

Big-O = how cost grows with input size n. As a statistician: it's the asymptotic
order of growth, exactly like asymptotic analysis — constants discarded.

**Hierarchy (fast → slow):** O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ)

Rules of thumb: halving each step → log n. Sort → n log n. Nested loop over the
same input → n². For n ≈ 10⁵ (typical constraint), an O(n²) solution is too slow —
that constraint is the interviewer telling you the target complexity.

## Python structure costs

| Operation | list | dict | set | deque |
|---|---|---|---|---|
| index `a[i]` | O(1) | — | — | O(n) |
| append (end) | O(1) | — | — | O(1) |
| insert/pop front | **O(n)** | — | — | **O(1)** |
| lookup by key | — | O(1) | — | — |
| `x in ...` | **O(n)** | O(1) | O(1) | O(n) |
| delete by key | — | O(1) | O(1) | — |

The two most common self-inflicted slowdowns:
1. `x in my_list` inside a loop → O(n²). Use a set.
2. `my_list.pop(0)` in a loop → O(n²). Use `deque.popleft()`.

## Structure selection guide ("I need to..." → use)

| Need | Structure | Cost |
|---|---|---|
| Look things up by key / count things | dict / Counter | O(1) |
| "Have I seen this before?" | set | O(1) |
| Process in arrival order (FIFO), expire oldest | deque (queue) | O(1) |
| Undo / most-recent-first / matching brackets (LIFO) | list (stack) | O(1) |
| Repeatedly grab min or max | heapq | O(log n) |
| Search sorted data | binary search / bisect | O(log n) |
| Hierarchical data, sorted order with inserts | tree / BST | O(log n) |
| Relationships / networks | graph (dict of lists) | varies |

## Sorting facts

- `sorted()` / `.sort()`: O(n log n), stable (ties keep original order).
- Sorting first often turns an O(n²) problem into O(n log n) + a linear pass.

## How to talk about complexity in an interview

After coding, always volunteer: "Time is O(n) because each element is processed once;
space is O(k) for the window contents." Stating it unprompted is a strong signal.
For amortized analysis (like the hit-counter queue): "each element is added once and
removed at most once, so total work is O(n) over n operations — amortized O(1) each."
