# Remove Duplicates from Sorted Array

**Source:** LeetCode 26 · **Difficulty:** Easy · **Topics:** Array, Two Pointers · **Solved:** 2026-09-24
**Link:** https://leetcode.com/problems/remove-duplicates-from-sorted-array/

## Problem
Given a sorted array, remove duplicates **in place** so each value appears once. The first `k` positions must hold the unique values in order. Return `k`. Example: `[1, 1, 2] → 2`, array starts with `[1, 2]`.

## My first observation
Because the array is sorted, a value is new exactly when it differs from the one before it.

## Attempts

### Attempt 1: Two pointers (read `i`, write `p`) ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. Return `p + 1`, not `p`
- **What happened:** I had to think about what to return at the end.
- **Why:** `p` is the **index** of the last unique value, not how many there are.
- **How I fixed it:** The count is `p + 1`.

## Final approach
1. `p = 0` points at the last unique value written.
2. `i` scans from 1. When `nums[i] != nums[i - 1]`, move `p` forward and write `nums[i]` there.
3. Return `p + 1`.

## Complexity
- **Time:** O(n)
- **Space:** O(1)

## Key idea
> Don't physically remove anything: overwrite the beginning of the same array with the unique values and ignore the rest.

_Imported from my Notion notes._
