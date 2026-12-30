# Two Sum

**Source:** LeetCode 1 · **Difficulty:** Easy · **Topics:** Array, Hash Map · **Solved:** 2026-12-25
**Link:** https://leetcode.com/problems/two-sum/

## Problem
I get a list `nums` and a number `target`, and return the indexes of the two numbers that add up to `target`. There is exactly one answer, and I can't use the same element twice. Example: `[2, 7, 11, 15], 9 → [0, 1]`. Limits: 2 to 10^4 numbers, and they can be negative.

## My first observation
The simple way is to try every pair. But for each number I already know which partner it needs: `target - num`.

## Attempts

### Attempt 1: Two loops ✅ Correct, but O(n²)
```py
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            return [i, j]
```
Starting `j` at `i + 1` means I never use the same element twice. Full code in `attempt_1.py`.

### Attempt 2: Dictionary of numbers I've seen ✅
See `solution.py`. The dictionary maps each number to its index, so finding the partner is one lookup.

## Where I got stuck

### 1. Why the brute force is O(1) space
- **What happened:** I said it's O(1) "because we don't store anything".
- **Why:** The answer was right, but the reason wasn't exact: I do store `i` and `j`.
- **How I fixed it:** O(1) means the memory **doesn't grow** when `nums` gets longer.

<details>
<summary>Longer explanation: why I check before I save</summary>

With `nums = [3, 2, 4]` and `target = 6`, saving first would go wrong at the first number:

```txt
i = 0, num = 3, needed = 3
save first:  seen = {3: 0}  →  3 is in seen  →  returns [0, 0]  (same element twice)
check first: seen = {}      →  not found     →  save, continue
i = 1, num = 2, needed = 4  →  not found     →  seen = {3: 0, 2: 1}
i = 2, num = 4, needed = 2  →  found         →  returns [1, 2]
```

</details>

## Final approach
1. Start with an empty dictionary `seen` (number → index).
2. For each number, compute `needed = target - num`.
3. If `needed` is in `seen`, return its index and the current index.
4. Otherwise save the current number and its index.

## Complexity
- **Time:** O(n) on average, one pass with O(1) lookups (attempt 1 was O(n²))
- **Space:** O(n) for the dictionary (attempt 1 was O(1))

## Key idea
> Don't search again for something I've already seen: remember it in a dictionary. I spend memory to save time.
