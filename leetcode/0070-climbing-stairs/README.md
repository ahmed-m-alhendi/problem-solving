# Climbing Stairs

**Source:** LeetCode 70 · **Difficulty:** Easy · **Topics:** Dynamic Programming · **Solved:** 2026-09-27
**Link:** https://leetcode.com/problems/climbing-stairs/

## Problem
There are `n` stairs and I can climb 1 or 2 steps at a time. How many distinct ways are there to reach the top? Example: `n = 3 → 3` (1+1+1, 1+2, 2+1).

## My first observation
I wrote the answers for small `n`: 1, 2, 3, 5, 8. That's the Fibonacci sequence: `ways(n) = ways(n - 1) + ways(n - 2)`.

## Attempts

### Attempt 1: Recursion ❌ Time Limit Exceeded
```py
return self.climbStairs(n - 1) + self.climbStairs(n - 2)
```
**Result:** 21/45 tests passed, TLE at `n = 44`. (Full code in `attempt_1.py`.)

### Attempt 2: Loop with two variables ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. Why the previous two values?
- **What happened:** I found the Fibonacci pattern but didn't know why it works.
- **Why:** I was looking at whole paths instead of the last move.
- **How I fixed it:** The last move is either 1 step (from `n - 1`) or 2 steps (from `n - 2`), so the ways add up.

### 2. Base case `n == 0`
- **What happened:** I first returned 0 for `n == 0`.
- **Why:** That broke the recurrence.
- **How I fixed it:** There is 1 way to be at step 0: take no steps.

### 3. Why `self.climbStairs(...)`?
- **What happened:** I didn't know why I needed `self.`, or whether to pass `self` again.
- **Why:** `climbStairs` is a method of the `Solution` class, and Python passes `self` automatically.
- **How I fixed it:** Call it as `self.climbStairs(n - 1)`, not `self.climbStairs(self, n - 1)`.

### 4. Time Limit Exceeded at n = 44
- **What happened:** The recursion was correct but too slow.
- **Why:** It calculated the same values again and again, O(2^n).
- **How I fixed it:** Keep only the previous two values and use a loop, O(n).

### 5. What do `one` and `two` mean?
- **What happened:** I thought they might be step numbers (like 3 and 4).
- **Why:** I hadn't written down what each variable represents.
- **How I fixed it:** They hold the **number of ways**: `one = ways(n - 2)`, `two = ways(n - 1)`.

<details>
<summary>Longer explanation</summary>

```txt
climbStairs(5)
├── climbStairs(4)
│   ├── climbStairs(3)   ← computed twice
│   └── climbStairs(2)
└── climbStairs(3)       ← computed twice
```

</details>

## Final approach
1. Start with `one, two = 0, 1`.
2. Repeat `n` times: `one, two = two, one + two`.
3. Return `two`.

## Complexity
- **Time:** O(n)
- **Space:** O(1)

## Key idea
> Look at the **last move**: it can only come from `n - 1` or `n - 2`.

_Imported from my Notion notes._
