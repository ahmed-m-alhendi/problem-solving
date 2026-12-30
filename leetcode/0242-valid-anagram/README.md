# Valid Anagram

**Source:** LeetCode 242 · **Difficulty:** Easy · **Topics:** String, Hash Map · **Solved:** 2026-12-25
**Link:** https://leetcode.com/problems/valid-anagram/

## Problem
I get two strings `s` and `t` and return `True` if `t` uses exactly the same letters as `s`, the same number of times. Example: `"anagram", "nagaram" → True`, `"rat", "car" → False`. Limits: up to 5 · 10^4 lowercase letters.

## My first observation
A set isn't enough: `"aab"` and `"abb"` both give `{"a", "b"}`. I need to know **how many times** each letter appears, so I need a dictionary.

## Attempts

### Attempt 1: Count, subtract, then check the sum ❌ Wrong answer
```py
if sum(matchings.values()) == 0:
    return True
```
**Result:** `"aab"` and `"abb"` return `True`, but they are not anagrams. (Full code in `attempt_1.py`.)

### Attempt 2: Count, subtract, then check every count ✅
See `solution.py`.

### Another solution: `Counter` ✅
```py
from collections import Counter

return Counter(s) == Counter(t)
```
`Counter` builds the same dictionary for me. Two Counters are equal when every letter has the same count.

## Where I got stuck

### 1. A sum of 0 doesn't mean every count is 0
- **What happened:** attempt 1 is wrong for `"aab"` and `"abb"`.
- **Why:** the counts end as `{a: 1, b: -1}`, and `1 + (-1) = 0`. The words have the same length, so the sum is **always** 0 and the check does nothing.
- **How I fixed it:** look at each count, and return `False` if any of them isn't 0.

<details>
<summary>Longer explanation: trace of "aab" and "abb"</summary>

```txt
count s = "aab"      →  {a: 2, b: 1}
subtract t = "abb"   →  {a: 1, b: -1}

sum of counts        →  0      (looks fine, but it's wrong)
check every count    →  1 != 0 (not an anagram)
```

</details>

## Final approach
1. If the lengths are different, return `False`.
2. Count the letters of `s` in a dictionary.
3. For each letter of `t`, return `False` if it isn't in the dictionary, otherwise subtract 1.
4. If any count isn't 0, return `False`. Otherwise return `True`.

`counts.get(char, 0) + 1` replaces my `if / else`: `get` returns 0 when the letter isn't there yet.

## Complexity
- **Time:** O(n), three loops one after the other
- **Space:** O(1), because there are at most 26 letters (O(k) for `k` different characters in general)

## Key idea
> A set tells me *if* something appeared. A dictionary tells me *how many times*.
