# Find the Index of the First Occurrence in a String

**Source:** LeetCode 28 · **Difficulty:** Easy · **Topics:** String · **Solved:** 2026-09-24
**Link:** https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/

## Problem
Return the first index where `needle` appears in `haystack`, or `-1` if it doesn't. Example: `haystack = "sadbutsad", needle = "sad" → 0`.

## My first observation
At each index I can check if `needle` starts there by slicing the same length out of `haystack`.

## Attempts

### Attempt 1: Slice at every index ✅
**Result:** See `solution.py`.

## Where I got stuck

No stuck points written down for this one. I solved it on the first try, then learned a cleaner way (see Attempts).

## Final approach
1. For every index `i`, compare `haystack[i:i + len(needle)]` with `needle`.
2. Return the first match, otherwise `-1`.

## Complexity
- **Time:** O(n · m)
- **Space:** O(m) for the slice

## Key idea
> `haystack[i:i + len(needle)] == needle` checks whether `needle` starts at index `i`.

_Imported from my Notion notes._
