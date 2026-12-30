# Fizz Buzz

**Source:** LeetCode 412 · **Difficulty:** Easy · **Topics:** Math, String, Simulation · **Solved:** 2026-12-25
**Link:** https://leetcode.com/problems/fizz-buzz/

## Problem
I get a number `n` and return a list of strings for 1 to `n`: `"FizzBuzz"` if the number is divisible by 3 and 5, `"Fizz"` if only by 3, `"Buzz"` if only by 5, and the number itself as text otherwise. Example: `n = 5 → ["1", "2", "Fizz", "4", "Buzz"]`. Limits: `1 <= n <= 10^4`.

## My first observation
There are four cases, and "divisible by both" has to be checked first. Otherwise 15 would stop at the `Fizz` check.

## Attempts

### Attempt 1: One loop with `if / elif / else` ✅
See `solution.py`. Accepted on LeetCode.

## Where I got stuck

Nothing big here. The first version I shared was missing the `else` and the `return`, so for `n = 2` it gave `None` instead of `["1", "2"]`. The full version has both.

## Final approach
1. Loop `i` from 1 to `n` (`range(1, n + 1)`, because `range` never includes the stop).
2. Check "3 and 5" first, then 3, then 5.
3. Otherwise add `str(i)`, because the list must hold strings.
4. Return the list.

`i % 15 == 0` is a shorter way to write the first check. I kept the longer one because it shows the rule more clearly.

## Complexity
- **Time:** O(n)
- **Space:** O(n) for the answer list

## Key idea
> Check the most specific case first, and make sure every path adds something.
