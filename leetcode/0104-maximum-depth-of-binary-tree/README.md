# Maximum Depth of Binary Tree

**Source:** LeetCode 104 · **Difficulty:** Easy · **Topics:** Tree, Recursion, DFS · **Solved:** 2026-11-04
**Link:** https://leetcode.com/problems/maximum-depth-of-binary-tree/

## Problem
Given the root of a binary tree, return the number of nodes on the longest path from the root down to a leaf. Example: `[3, 9, 20, null, null, 15, 7] → 3`.

## My first observation
The depth of a node is 1 (for itself) plus the deeper of its two subtrees.

## Attempts

### Attempt 1: Recursive DFS ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. Do I need a leaf case?
- **What happened:** I wondered whether leaves need their own `if`.
- **Why:** I hadn't seen that the `None` base case already covers them.
- **How I fixed it:** A leaf's two children are `None`, which return 0, so the leaf gets `1 + max(0, 0) = 1`. Only `None → 0` is needed.

<details>
<summary>Longer explanation</summary>

| Node | Calculation | Returns |
| --- | --- | --- |
| 4 | 1 + max(0, 0) | 1 |
| 2 | 1 + max(1, 0) | 2 |
| 3 | 1 + max(0, 0) | 1 |
| 1 | 1 + max(2, 1) | 3 |

</details>

## Final approach
1. If `root is None`, return 0.
2. Return `1 + max(depth(left), depth(right))`.

## Complexity
- **Time:** O(n)
- **Space:** O(h), O(n) for a skewed tree

## Key idea
> Define the empty case first (`None → 0`), then each node combines its children's answers on the way back up.

_Imported from my Notion notes._
