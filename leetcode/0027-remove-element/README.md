# Remove Element

**Source:** LeetCode 27 · **Difficulty:** Easy · **Topics:** Array, Two Pointers · **Solved:** 2026-09-24
**Link:** https://leetcode.com/problems/remove-element/

## Problem
Given an array `nums` and a value `val`, remove every `val` **in place**. The first `k` elements must be the values that are not `val`, in any order. Return `k`. Example: `nums = [3, 2, 2, 3], val = 3 → 2`.

## My first observation
Same idea as Remove Duplicates: one pointer reads, another pointer marks where to write the next value I keep.

## Attempts

### Attempt 1: Two pointers ✅
**Result:** See `solution.py`.

## Where I got stuck

No stuck points written down for this one. I solved it on the first try, then learned a cleaner way (see Attempts).

> Note to self: `k` and `p` always end up equal, and writing `"_"` isn't needed because the judge ignores everything after `k`. I could simplify this next time I review it.

## Final approach
1. `p` is where the next kept value goes.
2. Scan with `i`. If `nums[i] != val`, copy it to `nums[p]` and move `p` forward.
3. Return how many values I kept.

## Complexity
- **Time:** O(n)
- **Space:** O(1)

## Key idea
> Read pointer and write pointer: copy only the values I keep to the front.

_Imported from my Notion notes._
