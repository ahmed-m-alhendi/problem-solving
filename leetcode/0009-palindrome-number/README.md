# Palindrome Number

**Source:** LeetCode 9 · **Difficulty:** Easy · **Topics:** Math · **Solved:** 2026-09-20
**Link:** https://leetcode.com/problems/palindrome-number/

## Problem
Given an integer `x`, return `True` if it reads the same forwards and backwards, otherwise `False`. Example: `121 → True`, `-121 → False`, `10 → False`.

## My first observation
The quickest idea was to turn the number into a string and compare it with its reverse. Later I learned how to reverse the number with math only, digit by digit.

## Attempts

### Attempt 1: Reverse the string ✅
```py
s = str(x)
return s == s[::-1]
```
**Result:** Accepted. Simple, but it uses extra memory for the string.

### Attempt 2: Reverse the number with math ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. How do I get the digits without a string?
- **What happened:** I didn't know how to take a number apart digit by digit.
- **Why:** I only knew the string approach.
- **How I fixed it:** `x % 10` gives the last digit and `x //= 10` removes it. Building `reverse = reverse * 10 + d` puts the digits back in reverse order.

<details>
<summary>Longer explanation</summary>

```txt
x = 121
121 % 10 → 1   reverse = 0*10 + 1  = 1
 12 % 10 → 2   reverse = 1*10 + 2  = 12
  1 % 10 → 1   reverse = 12*10 + 1 = 121
121 == 121 → True
```

</details>

## Final approach
1. Save the original value.
2. While `x > 0`, take the last digit with `x % 10` and add it to `reverse`.
3. Remove the last digit with `x //= 10`.
4. Compare `reverse` with the original. Negative numbers never enter the loop, so they return `False`.

## Complexity
- **Time:** O(log x), one step per digit
- **Space:** O(1)

## Key idea
> `x % 10` gets the last digit, `x // 10` removes it.

_Imported from my Notion notes._
