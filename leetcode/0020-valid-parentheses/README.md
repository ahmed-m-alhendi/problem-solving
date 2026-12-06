# Valid Parentheses

**Source:** LeetCode 20 · **Difficulty:** Easy · **Topics:** Stack, String · **Solved:** 2026-09-21
**Link:** https://leetcode.com/problems/valid-parentheses/

## Problem
Given a string of `()[]{}`, return `True` if every bracket is closed by the same type, in the right order. Example: `"()[]{}" → True`, `"(]" → False`.

## My first observation
The most recent opening bracket must be closed first, so a stack fits: push on open, pop on close.

## Attempts

### Attempt 1: Push opening brackets ✅
```py
pairs = {")": "(", "]": "[", "}": "{"}
# on a closer: compare pairs[char] with stack[-1]
```
**Result:** Accepted. (Full code in `attempt_1.py`.)

### Attempt 2: Push the closer I expect ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. Two ways to use the dictionary
- **What happened:** I learned a second version where the map goes from opener to closer.
- **Why:** My version stored openers and had to look up the matching opener for every closer.
- **How I fixed it:** Push the **expected closing bracket** instead. Then a closer only needs `stack[-1] == char`. My code asks "does this closer match the opener?"; the new one asks "is this the closer I was expecting?"

## Final approach
1. For an opening bracket, push the closing bracket it needs.
2. For a closing bracket: if the stack is empty or the top is different, return `False`. Otherwise pop.
3. At the end the string is valid only if the stack is empty.

## Complexity
- **Time:** O(n)
- **Space:** O(n)

## Key idea
> Push what you expect to see next; then checking is a single comparison with the top of the stack.

_Imported from my Notion notes._
