# Longest Common Prefix

**Source:** LeetCode 14 · **Difficulty:** Easy · **Topics:** String · **Solved:** 2026-09-20
**Link:** https://leetcode.com/problems/longest-common-prefix/

## Problem
Given a list of strings, return the longest prefix they all share, or `""` if there is none. Example: `["flower", "flow", "flight"] → "fl"`.

## My first observation
The prefix can't be longer than the shortest string, so I compared every string against the shortest one, one column at a time.

## Attempts

### Attempt 1: Build the prefix in a list ✅
```py
for i in range(len(min_string)):
    for string in strs:
        if string[i] != min_string[i]: is_match = False
    if is_match: common_prefix.append(...)
```
**Result:** Accepted, but it uses a flag, an extra index and a list. (Full code in `attempt_1.py`.)

### Attempt 2: Return a slice as soon as a column fails ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. Too much bookkeeping
- **What happened:** My first version tracked `is_match`, `index` and a `common_prefix` list.
- **Why:** I was building the answer by hand instead of noticing it is just the start of `min_string`.
- **How I fixed it:** Return `min_string[:i]` at the first column that doesn't match. Slicing gives the prefix for free.

## Final approach
1. Find the shortest string.
2. For each index `i`, check that every string has the same character there.
3. At the first mismatch return `min_string[:i]`. If there is no mismatch, return `min_string`.

## Complexity
- **Time:** O(n · m), n strings of length up to m
- **Space:** O(1) extra

## Key idea
> The answer is a slice of the shortest string, so return `min_string[:i]` at the first mismatch.

_Imported from my Notion notes._
