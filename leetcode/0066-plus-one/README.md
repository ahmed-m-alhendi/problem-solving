# Plus One

**Source:** LeetCode 66 · **Difficulty:** Easy · **Topics:** Array, Math · **Solved:** 2026-09-26
**Link:** https://leetcode.com/problems/plus-one/

## Problem
A large integer is given as a list of digits. Add 1 and return the new list of digits. Example: `[1, 2, 9] → [1, 3, 0]`, `[9, 9] → [1, 0, 0]`.

## My first observation
My first idea was to turn the digits into a normal number, add 1 and turn it back.

## Attempts

### Attempt 1: Convert to int and back ✅
```py
num = int("".join(str(d) for d in digits)) + 1
return [int(d) for d in str(num)]
```
**Result:** Accepted, but it avoids the real idea. (Full code in `attempt_1.py`.)

### Attempt 2: Add from right to left with a carry ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. Missing the hint in "large integer"
- **What happened:** I converted the whole thing to an int.
- **Why:** I didn't notice the problem says *large* integer on purpose.
- **How I fixed it:** Work on the digits directly, like adding by hand: start at the right, a `9` becomes `0` and carries 1.

<details>
<summary>Longer explanation</summary>

```txt
[1, 2, 9] → 9 becomes 0, carry → [1, 3, 0]
[9, 9, 9] → all become 0       → [1, 0, 0, 0]
```

</details>

## Final approach
1. Loop from the last digit to the first.
2. If the digit is less than 9, add 1 and return.
3. Otherwise set it to 0 and keep going.
4. If every digit was 9, return `[1] + digits`.

## Complexity
- **Time:** O(n)
- **Space:** O(1) extra

## Key idea
> Addition starts at the rightmost digit; a 9 becomes 0 and carries 1.

_Imported from my Notion notes._
