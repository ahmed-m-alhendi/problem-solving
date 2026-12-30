# Ransom Note

**Source:** LeetCode 383 · **Difficulty:** Easy · **Topics:** String, Hash Map · **Solved:** 2026-12-30
**Link:** https://leetcode.com/problems/ransom-note/

## Problem
I get two strings, `ransomNote` and `magazine`, and return `True` if I can build the note from the letters of the magazine. Each letter in the magazine can be used only once. Example: `"aa", "ab" → False`, `"aa", "aab" → True`. Limits: up to 10^5 lowercase letters in each.

## My first observation
The magazine only needs to have **enough** of each letter. In 242 Valid Anagram the counts had to be equal, but here extra letters are fine.

## An idea I rejected before coding 🧠
Sort both strings, then take a slice from the magazine with the same length as the note, and compare them.

I tested it in my head and found an input that breaks it:

```txt
magazine   = "aac"  →  sorted "aac"  →  first 2 letters: "aa"
ransomNote = "ac"   →  sorted "ac"

"aa" != "ac"  →  the idea says False, but the answer is True
```

The extra `a` pushes the `c` out of the slice, so the letters I need are not always next to each other.

**Why I'm keeping this note:** I never wrote code for this idea. I found the counterexample by thinking ahead, before any test failed. In 242 I only saw that my idea was wrong after tracing it, so this is progress.

## Attempts

### Attempt 1: Count the magazine, then use the letters up ✅
See `solution.py`.

## Where I got stuck

### 1. I used `n` for two different sizes
- **What happened:** I said the first loop is O(n) and the second is O(n), but one `n` was the magazine and the other was the note.
- **Why:** I didn't name the sizes first. It's the same mistake as in 1672.
- **How I fixed it:** `m` is the length of the magazine and `n` is the length of the note. The loops run one after the other, so they add: O(m + n).

### 2. I said the space is O(length of the magazine)
- **What happened:** O(m) is a safe upper limit, but it's bigger than what the dictionary really needs.
- **Why:** I counted letters, but the dictionary stores **different** letters.
- **How I fixed it:** there are only 26 lowercase letters, so the dictionary never has more than 26 keys. That is O(1).

## Final approach
1. Count each letter of the magazine in a dictionary.
2. For each letter of the note, return `False` if it isn't in the dictionary or if its count is 0.
3. Otherwise subtract 1, because that letter is now used.
4. If every letter was found, return `True`.

## Complexity
- **Time:** O(m + n)
- **Space:** O(1), at most 26 keys (O(k) for `k` different characters in general)

## Key idea
> Count what I have, then use it up. "Enough" is not the same as "equal".

## Next time
Before I write code for an idea, I'll finish this sentence: "It doesn't work because, for the input ___, it gives ___." If I can't find a bad input, I'll code it.
