# Search Insert Position

**Source:** LeetCode 35 · **Difficulty:** Easy · **Topics:** Array, Binary Search · **Solved:** 2026-09-24
**Link:** https://leetcode.com/problems/search-insert-position/

## Problem
Given a sorted array of distinct integers and a `target`, return its index, or the index where it would be inserted to keep the array sorted. The runtime must be **O(log n)**. Example: `[1, 3, 5, 6], 5 → 2`, `[1, 3, 5, 6], 2 → 1`.

## My first observation
My first thought was to walk through the array and find where the target fits.

## Attempts

### Attempt 1: Linear scan ⚠️ Too slow for the requirement
```py
for i in range(len(nums)):
    if nums[i] == target: return i
    ...
```
**Result:** Logically correct, but O(n). The problem asks for O(log n). (Full code in `attempt_1.py`.)

### Attempt 2: Binary search ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. I didn't use the O(log n) requirement
- **What happened:** I wrote a linear scan even though the problem asked for O(log n).
- **Why:** I didn't connect "sorted + O(log n)" to binary search.
- **How I fixed it:** Sorted input plus O(log n) means binary search: halve the search range each step.

### 2. What to return when the target isn't found
- **What happened:** I wasn't sure which pointer gives the insert position.
- **Why:** When the loop ends, `left` has passed `right`.
- **How I fixed it:** `left` ends at the first position where the target fits without breaking the order, so return `left`.

## Final approach
1. `left, right = 0, len(nums) - 1`.
2. While `left <= right`: check `mid`. If equal, return it. If smaller, go right (`left = mid + 1`), else go left (`right = mid - 1`).
3. Return `left`.

## Complexity
- **Time:** O(log n)
- **Space:** O(1)

## Key idea
> In binary search, when the target isn't found, `left` ends at its insertion position.

_Imported from my Notion notes._
