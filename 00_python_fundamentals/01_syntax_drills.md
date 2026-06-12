# Python Syntax Drills — The Muscle-Memory Layer

**Rule: type every line by hand into a Python file or REPL. Reading this file does nothing.**
A drill is "done" when you can write it from a blank file without looking.

## Drill 1 — Core containers (do this until boring)

```python
# Lists: ordered, mutable
nums = [3, 1, 4, 1, 5]
nums.append(9)        # add to end
nums.pop()            # remove + return last item
nums.pop(0)           # remove + return item at index 0 (O(n) — slow!)
nums[0]               # first element
nums[-1]              # last element
len(nums)             # length
nums.sort()           # in-place sort
sorted(nums)          # returns a NEW sorted list
nums.reverse()        # in-place reverse
3 in nums             # membership test (O(n) for lists!)

# Dicts: key -> value, the interview workhorse
counts = {}
counts["a"] = 1                    # set
counts["a"] = counts.get("a", 0) + 1   # increment-or-create (MEMORIZE this line)
"a" in counts                      # O(1) membership
counts.keys(); counts.values(); counts.items()
del counts["a"]

# Sets: unique items, O(1) membership
seen = set()
seen.add(5)
5 in seen             # O(1) — use a set whenever you only need membership
seen.discard(5)       # remove without erroring if absent

# Tuples: immutable, hashable (usable as dict keys / set members)
point = (2, 3)
grid_seen = {(0, 0), (1, 2)}
```

## Drill 2 — Slicing (interviewers expect this to be instant)

```python
s = "abcdefg"
s[0:3]    # 'abc'  (end index is EXCLUSIVE)
s[:3]     # 'abc'
s[3:]     # 'defg'
s[-2:]    # 'fg'    last two
s[::-1]   # 'gfedcba'  reversed (works on lists too)
s[::2]    # 'aceg'  every other
```

## Drill 3 — Loops, the interview way

```python
for i in range(5):              # 0,1,2,3,4
for i in range(2, 8, 2):        # 2,4,6
for i, x in enumerate(nums):    # index AND value — use this, not range(len(...))
for a, b in zip(list1, list2):  # walk two lists in lockstep
for k, v in counts.items():     # dict keys and values

while left < right:             # the two-pointer skeleton
    ...
    left += 1                   # there is no ++ in Python
```

## Drill 4 — Strings

```python
s.split(",")          # string -> list
" ".join(words)       # list -> string (joiner goes FIRST)
s.strip()             # trim whitespace
s.lower(); s.upper()
s.replace("a", "b")
s.startswith("ab"); s.endswith("fg")
s.isdigit(); s.isalpha(); s.isalnum()
ord("a")              # 97 — char to number
chr(97)               # 'a' — number to char
f"count is {n}"       # f-strings for any output
# Strings are IMMUTABLE: build with a list, join at the end
chars = list(s); chars[0] = "X"; s = "".join(chars)
```

## Drill 5 — Functions and common stumbles

```python
def two_sum(nums, target):
    seen = {}                       # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []

# Stumbles that cost interview minutes:
# 1. Integer division:  7 // 2 == 3,   7 / 2 == 3.5
# 2. Copying a list:    b = a[:]   (b = a is a REFERENCE, not a copy)
# 3. max/min/sum:       max(nums), min(nums), sum(nums) — built in, free
# 4. Infinity:          float("inf"), float("-inf") — great initial best-so-far
# 5. Multiple return:   return i, j   →   a, b = f()
# 6. Swap:              a, b = b, a   (no temp variable needed)
# 7. Chained compare:   if 0 <= i < len(nums):
```

## Drill 6 — Reading input / simple I/O (for non-LeetCode settings)

```python
n = int(input())
nums = [int(x) for x in input().split()]
print(result)
```

## The Translation Workout (Week 3 core exercise)

For each item below: solve it on paper in plain English first (you can already do this),
then time how long it takes to type working code. Target: under 8 minutes each.

1. FizzBuzz
2. Reverse a string without `[::-1]`
3. Check if a string is a palindrome
4. Find the most frequent element in a list
5. Merge two sorted lists into one sorted list
6. Count vowels in a string
7. Return all pairs in a list that sum to a target
8. Compute a moving average over a list with window k  ← (sound familiar?)
9. Remove duplicates from a list, preserving order
10. Given a paragraph, return word frequencies sorted by count descending

Re-do all ten, cold, one week later. Log times in `PROGRESS.md`.
