# Contains Duplicate

**Source:** LeetCode 217 · **Difficulty:** Easy · **Topics:** Array, Hash Set · **Solved:** 2026-12-25
**Link:** https://leetcode.com/problems/contains-duplicate/

## Problem
I get a list `nums` and return `True` if any value appears at least twice, and `False` if all values are different. Example: `[1, 2, 3, 1] → True`. Limits: up to 10^5 numbers.

## My first observation
The slow way is to add every number to a list and check if I've seen it before. The fast way is a set: it removes repeats, so if the set is shorter than the list, there was a duplicate.

## Attempts

### Attempt 1: Compare the length of the list and the set ✅
```py
unique_nums = set(nums)
return False if len(nums) == len(unique_nums) else True
```
Correct. In `solution.py` the last line returns the comparison directly.

## Where I got stuck

### 1. I thought searching in a set is O(n)
- **What happened:** I got the right total, O(n), but I said the search in the set costs O(n).
- **Why:** I was thinking of a list, where Python checks the items one by one.
- **How I fixed it:** a set uses the value's hash to jump almost directly to its place, so `x in my_set` is O(1) on average. The O(n) comes from building the set. My code doesn't search at all, it only compares two lengths.

### 2. `return False if ... else True`
- **What happened:** I wrote a long line to return a boolean.
- **Why:** I forgot my lesson from 100 Same Tree: a comparison is already `True` or `False`.
- **How I fixed it:** `return len(nums) != len(unique_nums)`

<details>
<summary>Longer explanation: list search and set search</summary>

```txt
x in my_list   checks items one by one   O(n)
x in my_set    jumps to the place        O(1) on average
```

Searching a list for each of the `n` numbers is O(n²). With `n = 100,000` that's far too slow.

</details>

## Final approach
1. Build a set from `nums`.
2. Return whether the two lengths are different.

## Complexity
- **Time:** O(n) to build the set (`len` is O(1))
- **Space:** O(n), because the set holds every number when they are all different

## Key idea
> Need to know "have I seen this?" Use a set, because the check is O(1) on average.
