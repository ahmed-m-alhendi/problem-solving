# Concatenation of Array

**Source:** LeetCode 1929 · **Difficulty:** Easy · **Topics:** Array, Simulation · **Solved:** 2026-12-18
**Link:** https://leetcode.com/problems/concatenation-of-array/

## Problem
I get a list `nums` of length `n` and return a new list `ans` of length `2n`, where `ans[i] == nums[i]` and `ans[i + n] == nums[i]`. In other words, `nums` written twice in a row. Example: `[1, 2, 1] → [1, 2, 1, 1, 2, 1]`. Limits: `1 <= n <= 1000`.

## My first observation
Every value in `nums` shows up twice: once at its own index `i`, and once `n` places later at `i + n`. So one loop over `nums` can fill both spots.

## Attempts

### Attempt 1: Fill a list of size 2n with one loop ✅
See `solution.py`. I made a list of `2n` slots, then for every `i` I wrote `nums[i]` into `ans[i]` and `ans[i + n]`.

### Second solution: `nums * 2` ✅
```py
return nums * 2
```
In Python, `list * k` builds a **new** list with the items repeated `k` times, so `nums` itself doesn't change.

## Where I got stuck

The code itself went quickly. My stuck point was the complexity.

### 1. I thought making the list was O(1)
- **What happened:** I said `[1] * (2 * len(nums))` and `nums * 2` were O(1) because they are one short line.
- **Why:** I counted lines of code instead of the work Python does. To build a list with `2n` items, Python has to write all `2n` items.
- **How I fixed it:** I asked "how many items does Python have to write?" The answer grows with `n`, so it's O(n) time, and the new list takes O(n) space.

### 2. Is it O(4n) or O(n)?
- **What happened:** My version does about `2n` writes to fill the list and `2n` more in the loop, so I wondered if it's O(4n).
- **Why:** Big-O describes how the cost **grows**, not the exact count.
- **How I fixed it:** Constants are dropped. If `n` doubles, `4n` and `n` both double, so both are O(n). (The memory is `2n` slots, not `4n`, since the loop overwrites the same slots.)

<details>
<summary>Longer explanation</summary>

```txt
          4n        n        n²
n = 10    40        10       100
n = 1000  4000      1000     1,000,000
```

`4n` and `n` grow in a straight line. `n²` is a different kind of growth, and that's the kind of difference Big-O cares about.

A Python trap with `*` on lists: it's fine for numbers, but nested lists get shared.

```py
grid = [[0]] * 3
grid[0][0] = 5
print(grid)  # [[5], [5], [5]]  (all three are the same inner list)
```

</details>

## Final approach
1. Let `n = len(nums)` and make `ans = [None] * (2 * n)`. The starting value doesn't matter because every slot gets overwritten.
2. For each `i` in `range(n)`, set `ans[i] = nums[i]` and `ans[i + n] = nums[i]`.
3. Return `ans`.

## Complexity
- **Time:** O(n)
- **Space:** O(n) for the new list (both versions)

## Key idea
> One line of code is not one step: building a list of size `n` costs O(n) time and O(n) space.

## Next time
I jumped straight to code and skipped the Understand and Examples steps. It was fine here, but on harder problems I'll restate the problem and work a small example by hand first.
