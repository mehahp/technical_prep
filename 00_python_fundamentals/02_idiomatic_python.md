# Idiomatic Python — The 20% That Solves 80% of Problems

## `collections` — learn these three, they appear constantly

```python
from collections import Counter, defaultdict, deque

# Counter: frequency counts in one line
Counter("mississippi")            # {'i': 4, 's': 4, 'p': 2, 'm': 1}
Counter(nums).most_common(2)      # top-2 [(value, count), ...]

# defaultdict: dict with automatic default values — no KeyError dance
graph = defaultdict(list)
graph[u].append(v)                # no need to check if u exists first

groups = defaultdict(int)
groups[key] += 1                  # auto-starts at 0

# deque: O(1) append AND pop from BOTH ends (lists are O(n) at the front)
q = deque()
q.append(x)        # add right
q.popleft()        # remove left  → this is your queue / BFS / sliding window tool
q.appendleft(x); q.pop()          # it's a stack too
```

## Comprehensions

```python
squares = [x * x for x in range(10)]
evens   = [x for x in nums if x % 2 == 0]
lookup  = {word: len(word) for word in words}
unique  = {x % 10 for x in nums}
matrix  = [[0] * cols for _ in range(rows)]   # 2-D grid (NEVER [[0]*c]*r — shared rows!)
```

## Sorting with keys (huge in interviews)

```python
words.sort(key=len)                       # by length
people.sort(key=lambda p: p[1])           # by second field
people.sort(key=lambda p: (-p[1], p[0]))  # count desc, then name asc
intervals.sort()                          # tuples/lists sort by first element — interval problems
```

## heapq — priority queue (top-k problems; statisticians: it's a fast running-min)

```python
import heapq
heap = []
heapq.heappush(heap, x)
smallest = heapq.heappop(heap)       # always the MINIMUM
heapq.heappush(heap, -x)             # max-heap trick: negate on the way in/out
heapq.nlargest(k, nums)              # top-k in one line
heapq.nsmallest(k, nums, key=f)
```

## Misc power tools

```python
any(x > 0 for x in nums); all(x > 0 for x in nums)
max(nums, key=counts.get)            # argmax — the value with the highest count
import bisect
bisect.bisect_left(sorted_list, x)   # binary search insertion point, one line
import itertools
itertools.combinations(nums, 2); itertools.permutations(nums)
```

## NumPy/pandas vs. plain Python in interviews

You likely know `pandas` better than plain Python. **In coding rounds, assume pandas is
NOT allowed** unless told otherwise — algorithm questions are about plain-Python
fluency. (In DS-specific "manipulate this dataframe" rounds, pandas is expected; keep
those skills warm but separate.) Mapping your instincts:

| pandas instinct | plain-Python equivalent |
|---|---|
| `value_counts()` | `Counter(nums)` |
| `groupby().agg()` | `defaultdict(list)` then loop |
| `sort_values()` | `sorted(items, key=...)` |
| `rolling(k).sum()` | sliding window with a running total |
| boolean mask filter | list comprehension with `if` |
