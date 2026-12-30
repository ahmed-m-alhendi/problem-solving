# Find Numbers with Even Number of Digits

**Source:** LeetCode 1295 · **Difficulty:** Easy · **Topics:** Array, Math · **Solved:** 2026-12-25
**Link:** https://leetcode.com/problems/find-numbers-with-even-number-of-digits/

## Problem
I get a list `nums` and return how many of the numbers have an even number of digits. Example: `[12, 345, 2, 6, 7896] → 2` (12 and 7896). Limits: up to 500 numbers, each from 1 to 100,000.

## My first observation
If I turn a number into text, its length is the number of digits.

## Attempts

### Attempt 1: `len(str(num))` and a counter ✅
See `solution.py`.

## Where I got stuck

### 1. Giving the full complexity
- **What happened:** I said the time is O(n), which is right, but I didn't explain the digits, and I left out the space.
- **Why:** `str(num)` hides a small loop over the digits, like `sum(row)` did in 1672.
- **How I fixed it:** the exact cost is O(n · d), where `d` is the number of digits. Here `d` is at most 6, a constant, so it becomes O(n). The space is O(1), because I only keep one counter and one short string at a time.

## Final approach
1. Start `count = 0`.
2. For each number, if `len(str(num))` is even, add 1.
3. Return `count`.

## Complexity
- **Time:** O(n) (O(n · d) with `d <= 6`)
- **Space:** O(1)

## Key idea
> A hidden loop can be dropped only when the limits keep it small.

## Next time
I'll give both time **and** space without being asked.
