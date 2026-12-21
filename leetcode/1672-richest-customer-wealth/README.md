# Richest Customer Wealth

**Source:** LeetCode 1672 · **Difficulty:** Easy · **Topics:** Array, Matrix · **Solved:** 2026-12-18
**Link:** https://leetcode.com/problems/richest-customer-wealth/

## Problem
I get an `m x n` grid `accounts`, where `accounts[i][j]` is the money customer `i` has in bank `j`. A customer's wealth is the sum of their row. I return the biggest wealth (a number, not an index). Example: `[[1,5],[7,3],[3,5]] → 10` (customer 1 has 7 + 3). Limits: `1 <= m, n <= 50`, `1 <= accounts[i][j] <= 100`.

## My first observation
I broke it down: every row is one customer, every column is one bank, and the sum of one row is that customer's wealth. So the answer is the biggest row sum.

## Attempts

### Attempt 1: List of all wealths, then `max()` ✅
```py
wealths = []
for account in accounts:
    wealths.append(sum(account))
return max(wealths)
```
Correct, but the list stores `m` numbers. Full code in `attempt_1.py`.

### Attempt 2: Keep only the biggest wealth so far ✅
See `solution.py`. One variable `max_wealth`. I compare each new row sum with it and update it when the new one is bigger.

## Where I got stuck

### 1. I said the time complexity was "n"
- **What happened:** I wrote O(n), but this problem has two sizes: `m` customers and `n` banks.
- **Why:** I didn't say which size I meant, and I hesitated about whether `sum(account)` counts as work.
- **How I fixed it:** The loop runs `m` times, and `sum` is a hidden loop over `n` items. The work is nested, so it's **O(m·n)**. Same lesson as 1929: one line of code is not one step.

### 2. I computed `sum(account)` twice
- **What happened:** In my O(1)-space version I wrote `if sum(account) > max_wealth: max_wealth = sum(account)`.
- **Why:** I called `sum` once to compare it and again to save it, which adds the same row twice.
- **How I fixed it:** Save it once in a variable (`wealth = sum(account)`), then compare and assign. The Big-O is the same, but there's half the work and the code is easier to read.

<details>
<summary>Longer explanation: nested work multiplies</summary>

```txt
for account in accounts:     # runs m times
    sum(account)             #   each time: n additions
                             # total: m * n
```

Two loops **one after the other** add: O(m + n).
One loop **inside** another multiplies: O(m · n).

**Why 0 is a safe starting value:** every amount is at least 1, so every customer's wealth is at least `n ≥ 1`, and the first row always replaces 0. If negative numbers were allowed, I'd start with `float('-inf')` or with the first row's sum.

</details>

## Final approach
1. Start `max_wealth = 0`.
2. For each row, compute `wealth = sum(row)`.
3. If `wealth > max_wealth`, update `max_wealth`.
4. Return `max_wealth`.

(Python one-liner with the same complexity: `return max(sum(row) for row in accounts)`. The generator doesn't build a list, so it's also O(1) extra space.)

## Complexity
- **Time:** O(m·n), since every cell is added once
- **Space:** O(1) (attempt 1 used O(m) for the list)

## Key idea
> When a line calls a built-in like `sum`, `max` or `in` on a list, count the loop hiding inside it. Nested work multiplies.

## Next time
I named every size in the problem (`m` and `n`) before giving a complexity. And if I only need the best value, I keep one variable instead of a whole list.
