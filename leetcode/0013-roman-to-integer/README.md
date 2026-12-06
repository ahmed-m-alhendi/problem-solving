# Roman to Integer

**Source:** LeetCode 13 · **Difficulty:** Easy · **Topics:** Hash Map, String · **Solved:** 2026-09-20
**Link:** https://leetcode.com/problems/roman-to-integer/

## Problem
Convert a Roman numeral string (like `"MCMXCIV"`) to an integer. Example: `"IV" → 4`, `"LVIII" → 58`.

## My first observation
I saw that the special pairs (`IV`, `IX`, `XL`, `XC`, `CD`, `CM`) are the tricky part, so I first handled each one separately.

## Attempts

### Attempt 1: Handle every special pair separately ✅
```py
for pair in ["IV", "IX", "XL", "XC", "CD", "CM"]:
    if pair in s:
        output += CONS[pair]
        s = s.replace(pair, "")
```
**Result:** Accepted, but it needs a list of every special case. (Full code in `attempt_1.py`.)

### Attempt 2: One general rule ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. Too many special cases
- **What happened:** My first solution listed all six subtractive pairs by hand.
- **Why:** I didn't look for the rule that creates those pairs.
- **How I fixed it:** I asked "what general rule produces all of these cases?" A smaller value **before** a larger one is subtracted, otherwise it is added.

<details>
<summary>Longer explanation</summary>

```txt
M    C    M    I  V
1000 100  1000 1  5
+1000 -100 +1000 -1 +5  = 1904
```

</details>

## Final approach
1. Map each single letter to its value.
2. Go through the string. If the current value is smaller than the next one, subtract it.
3. Otherwise add it.

## Complexity
- **Time:** O(n)
- **Space:** O(1)

## Key idea
> Instead of handling every special case, ask: what general rule produces all of them?

_Imported from my Notion notes._
