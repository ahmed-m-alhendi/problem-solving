# Length of Last Word

**Source:** LeetCode 58 · **Difficulty:** Easy · **Topics:** String · **Solved:** 2026-09-24
**Link:** https://leetcode.com/problems/length-of-last-word/

## Problem
Given a string of words and spaces, return the length of the last word. Example: `"   fly me   to   the moon  " → 4`.

## My first observation
There can be extra spaces at the end, so the last item after splitting may be empty.

## Attempts

### Attempt 1: `split(" ")` and walk backwards ✅
```py
words = s.split(" ")
for i in range(len(words) - 1, -1, -1):
    if words[i] != "": return len(words[i])
```
**Result:** Accepted. (Full code in `attempt_1.py`.)

### Attempt 2: `split()` with no argument ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. Looping backwards with `range`
- **What happened:** I needed index 0 to be included when looping from the end.
- **Why:** `range(start, stop, step)` never includes `stop`.
- **How I fixed it:** Use `-1` as the stop: `range(len(x) - 1, -1, -1)` gives `..., 1, 0`.

### 2. `split(" ")` vs `split()`
- **What happened:** `split(" ")` gave me empty strings for repeated spaces.
- **Why:** With an argument, Python splits on every single space.
- **How I fixed it:** `split()` with no argument handles leading, trailing and repeated spaces, so `s.split()[-1]` is the last word.

## Final approach
1. Split the string with `split()`.
2. Return the length of the last item.

## Complexity
- **Time:** O(n)
- **Space:** O(n) for the list of words

## Key idea
> Prefer `s.split()` over `s.split(" ")` when spaces can repeat.

_Imported from my Notion notes._
