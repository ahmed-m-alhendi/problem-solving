# Sqrt(x)

**Source:** LeetCode 69 · **Difficulty:** Easy · **Topics:** Math, Binary Search · **Solved:** 2026-09-26
**Link:** https://leetcode.com/problems/sqrtx/

## Problem
Given a non-negative integer `x`, return its square root rounded down, without using `**` or `sqrt`. Example: `8 → 2`.

## My first observation
I'm looking for the largest integer whose square is `<= x`, and the squares grow as the number grows, so binary search fits.

## Attempts

### Attempt 1: Binary search on the answer ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. Which pointer is the answer?
- **What happened:** When there is no exact square root, the loop ends without returning.
- **Why:** At the end `right < left`, and `right` is the last value whose square was not too big.
- **How I fixed it:** Return `right`: it is the largest number with `mid * mid <= x`.

<details>
<summary>Longer explanation</summary>

```txt
x = 10:  3² = 9 ≤ 10,  4² = 16 > 10  →  answer 3
```

</details>

## Final approach
1. If `x < 2`, return `x`.
2. Search between `1` and `x // 2`.
3. If `mid * mid` is too small go right, if too big go left, if equal return `mid`.
4. Return `right`.

## Complexity
- **Time:** O(log x)
- **Space:** O(1)

## Key idea
> Binary search on the answer: find the largest value that satisfies a condition (`mid * mid <= x`).

_Imported from my Notion notes._
