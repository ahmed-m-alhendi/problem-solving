# Same Tree

**Source:** LeetCode 100 · **Difficulty:** Easy · **Topics:** Tree, Recursion, DFS · **Solved:** 2026-10-08
**Link:** https://leetcode.com/problems/same-tree/

## Problem
Given two binary trees `p` and `q`, return `True` if they have the same structure and the same values. Example: `[1, 2, 3]` and `[1, 2, 3]` → `True`, `[1, 2]` and `[1, null, 2]` → `False`.

## My first observation
I had just learned inorder traversal, so I thought I could traverse both trees and compare the lists.

## Attempts

### Attempt 1: Compare inorder traversals ❌ Wrong answer
```py
return inorderTraverse(p) == inorderTraverse(q)
```
**Result:** `[1, null, 2]` and `[1, 2]` both give `[1, 2]`, but the trees are different. (Full code in `attempt_1.py`.)

### Attempt 2: Compare both trees at the same time ❌ AttributeError
```py
if p == None and q == None: return True
elif p.val != q.val: ...
```
**Result:** `'NoneType' object has no attribute 'val'` when only one side was `None`.

### Attempt 3: Add the "one is None" case ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. Traversal loses the structure
- **What happened:** Two different trees gave the same inorder list.
- **Why:** A list of values doesn't say where each node was.
- **How I fixed it:** Compare the corresponding nodes of the two trees directly, at the same time.

### 2. AttributeError: 'NoneType' object has no attribute 'val'
- **What happened:** My code crashed when `p` was a node and `q` was `None`.
- **Why:** I only checked "both None", then went straight to `p.val != q.val`.
- **How I fixed it:** Add `elif p == None or q == None: return False` before touching `.val`.

### 3. Combining the two recursive answers
- **What happened:** I wasn't sure how to say "both sides must match".
- **Why:** Each call already returns `True` or `False`.
- **How I fixed it:** Use `and`: left must be the same **and** right must be the same.

<details>
<summary>Longer explanation</summary>

```txt
1. Both empty?        → True
2. One empty?         → False
3. Values different?  → False
4. Otherwise          → same(left, left) and same(right, right)
```

</details>

## Final approach
1. Both `None` → `True`.
2. Exactly one `None` → `False`.
3. Different values → `False`.
4. Otherwise recurse on the left pair and the right pair, joined with `and`.

## Complexity
- **Time:** O(n)
- **Space:** O(h)

## Key idea
> For two trees, recurse on both at once, and check the "one is None" case before using `.val`.

_Imported from my Notion notes._
