# Watermelon

**Source:** Codeforces 4A · **Difficulty:** 800 · **Topics:** Math · **Solved:** 2026-12-25
**Link:** https://codeforces.com/problemset/problem/4/A

## Problem
I read the weight `w` of a watermelon and print `YES` if it can be cut into two parts that both weigh an even, positive number of kilos. Otherwise I print `NO`. The parts don't have to be equal. Example: `8 → YES` (for example 2 + 6). Limits: `1 <= w <= 100`.

## My first observation
Even + even is always even, so `w` must be even. The special case is `w = 2`: the only split is 1 + 1, and 1 is odd.

## Attempts

### Attempt 1: One condition ✅
See `solution.py`. For the repo, the check is in a `solve` function so it can be tested without typing input.

## Where I got stuck
I didn't get stuck on the idea. This was my first input/output problem: there is no function to fill in, so I read the input and print the answer myself.

## Final approach
1. Read one line and turn it into a number: `int(input())`.
2. If `w > 2` and `w` is even, print `YES`. Otherwise print `NO`.

This works because any even `w` from 4 up can be split into `2` and `w - 2`, and both are even.

## Complexity
- **Time:** O(1)
- **Space:** O(1)

## Key idea
> Input is always text, so use `int` before doing math. And test the smallest values: `w = 2` is the trap.
