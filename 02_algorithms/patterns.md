# Algorithm Patterns — The ~15 Templates Behind "2,000 Problems"

Interview problems are pattern recognition. Each pattern below has: trigger phrases,
a code skeleton, and a curated problem set (Easy → Medium). Solve them in order.

---

## 1. Hash-map counting / lookup
**Triggers:** "find duplicates", "two sum", "anagram", "first unique", "group by".
```python
seen = {}
for i, x in enumerate(nums):
    if target - x in seen:
        return [seen[target - x], i]
    seen[x] = i
```
**Problems:** LC 1 Two Sum · LC 217 Contains Duplicate · LC 242 Valid Anagram ·
LC 49 Group Anagrams · LC 560 Subarray Sum Equals K

## 2. Two pointers
**Triggers:** sorted array, "pair that sums to", palindrome, in-place removal.
```python
left, right = 0, len(nums) - 1
while left < right:
    s = nums[left] + nums[right]
    if s == target: return [left, right]
    elif s < target: left += 1
    else: right -= 1
```
**Problems:** LC 125 Valid Palindrome · LC 167 Two Sum II · LC 283 Move Zeroes ·
LC 15 3Sum · LC 11 Container With Most Water

## 3. Sliding window ← (the hit-counter family)
**Triggers:** "within a window", "last k elements / 5 minutes", "longest substring
that...", "moving average", contiguous subarray.
```python
window_sum, left, best = 0, 0, 0
for right in range(len(nums)):
    window_sum += nums[right]            # grow window on the right
    while window_breaks_constraint:      # shrink from the left
        window_sum -= nums[left]
        left += 1
    best = max(best, right - left + 1)
```
**Problems:** LC 933 Recent Calls · LC 643 Max Average Subarray · **LC 362 Hit
Counter (your question — `03_problems/hit_counter/`)** · LC 3 Longest Substring
Without Repeating · LC 209 Minimum Size Subarray Sum

## 4. Prefix sums (statisticians: this is a CDF — sums of ranges via differences)
**Triggers:** "sum of subarray between i and j", "range queries", many sum queries.
```python
prefix = [0]
for x in nums:
    prefix.append(prefix[-1] + x)
# sum(nums[i:j]) == prefix[j] - prefix[i]
```
**Problems:** LC 303 Range Sum Query · LC 724 Find Pivot Index · LC 560 (again — with hashmap)

## 5. Binary search
**Triggers:** sorted input, "find the smallest x such that...", O(log n) required.
```python
lo, hi = 0, len(nums) - 1
while lo <= hi:
    mid = (lo + hi) // 2
    if nums[mid] == target: return mid
    elif nums[mid] < target: lo = mid + 1
    else: hi = mid - 1
return -1
```
**Problems:** LC 704 Binary Search · LC 35 Search Insert Position · LC 278 First Bad
Version · LC 153 Min in Rotated Sorted Array

## 6. Stack
**Triggers:** matching brackets, "most recent", undo, "next greater element".
```python
stack = []
for ch in s:
    if ch in "([{": stack.append(ch)
    elif not stack or not matches(stack.pop(), ch): return False
return not stack
```
**Problems:** LC 20 Valid Parentheses · LC 155 Min Stack · LC 739 Daily Temperatures

## 7. Intervals (sort first!)
**Triggers:** meetings, ranges, "merge overlapping", scheduling.
**Problems:** LC 252 Meeting Rooms · LC 56 Merge Intervals · LC 435 Non-overlapping Intervals

## 8. Linked list
**Triggers:** the input IS a linked list. Two techniques: slow/fast pointers, dummy head.
**Problems:** LC 206 Reverse List · LC 141 Cycle Detection · LC 21 Merge Two Sorted Lists

## 9. Tree BFS / DFS
**Triggers:** binary tree anything. DFS = recursion; BFS = deque, level by level.
```python
def dfs(node):                          # O(n) visits every node once
    if not node: return 0
    return 1 + max(dfs(node.left), dfs(node.right))

def bfs(root):
    q = deque([root])
    while q:
        for _ in range(len(q)):          # one level at a time
            node = q.popleft()
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
```
**Problems:** LC 104 Max Depth · LC 226 Invert Tree · LC 102 Level Order ·
LC 235 LCA of BST · LC 98 Validate BST

## 10. Graph BFS / DFS
**Triggers:** grid, islands, network, "connected", course prerequisites.
**Problems:** LC 200 Number of Islands · LC 733 Flood Fill · LC 547 Provinces

## 11. Heap / top-k
**Triggers:** "k largest", "k most frequent", "median of stream".
**Problems:** LC 215 Kth Largest · LC 347 Top K Frequent · LC 973 K Closest Points

## 12. Greedy
**Triggers:** "maximum profit", "minimum number of...", local choice works globally.
**Problems:** LC 121 Best Time to Buy/Sell Stock · LC 55 Jump Game · LC 53 Maximum Subarray

## 13. Backtracking (recognition level for DS roles)
**Triggers:** "all combinations / permutations / subsets".
**Problems:** LC 78 Subsets · LC 46 Permutations

## 14. Dynamic programming, 1-D only (low priority for DS roles)
**Triggers:** "number of ways", "max/min cost to reach", choices with overlap.
**Problems:** LC 70 Climbing Stairs · LC 198 House Robber · LC 322 Coin Change

---

## Pattern recognition drill (Phase 3 exit test)

Open any problem list, read ONLY the problem statement, and write down which pattern
it is — don't solve it. Do 10 in a row, check against solution tags. ≥8/10 = pass.
