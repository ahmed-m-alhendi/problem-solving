# Add Binary

**Source:** LeetCode 67 · **Difficulty:** Easy · **Topics:** Math, String · **Solved:** 2026-09-26
**Link:** https://leetcode.com/problems/add-binary/

## Problem
Given two binary strings `a` and `b`, return their sum as a binary string. Example: `"11" + "1" → "100"`.

## My first observation
Python can convert binary strings with `int(a, 2)` and back with `bin()`.

## Attempts

### Attempt 1: Python built-ins ✅
```py
return bin(int(a, 2) + int(b, 2))[2:]
```
**Result:** Accepted, but it hides how binary addition works. (Full code in `attempt_1.py`.)

### Attempt 2: Add by hand with a carry ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. How binary addition works
- **What happened:** I needed to learn the rules to do it without built-ins.
- **Why:** I hadn't added in base 2 by hand before.
- **How I fixed it:** It is the same as normal addition, but you carry when the sum reaches 2: digit = `total % 2`, carry = `total // 2`.

<details>
<summary>Longer explanation</summary>

| Addition | Result | Carry |
| --- | --- | --- |
| 0 + 0 | 0 | 0 |
| 0 + 1 | 1 | 0 |
| 1 + 1 | 0 | 1 |
| 1 + 1 + 1 | 1 | 1 |

</details>

## Final approach
1. Start `i` and `j` at the ends of `a` and `b`, with `carry = 0`.
2. While there are digits left or a carry: add them, append `total % 2`, set `carry = total // 2`.
3. Reverse the result and join it.

## Complexity
- **Time:** O(n)
- **Space:** O(n)

## Key idea
> Binary addition is normal addition that carries at 2 instead of 10.

_Imported from my Notion notes._
