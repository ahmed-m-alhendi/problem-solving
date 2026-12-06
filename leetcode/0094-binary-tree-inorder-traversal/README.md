# Binary Tree Inorder Traversal

**Source:** LeetCode 94 · **Difficulty:** Easy · **Topics:** Tree, Recursion, DFS · **Solved:** 2026-10-07
**Link:** https://leetcode.com/problems/binary-tree-inorder-traversal/

## Problem
Given the root of a binary tree, return its values in **inorder**: Left → Node → Right. Example: `[1, null, 2, 3] → [1, 3, 2]`.

## My first observation
I first tried to list different cases: an empty node, a leaf, a node with no left child, a node with a left child.

## Attempts

### Attempt 1: One recursive rule for every node ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. Too many special cases
- **What happened:** I tried to handle leaves, missing left children and missing right children separately.
- **Why:** Trees have too many shapes to handle each one.
- **How I fixed it:** Find one rule that works at every node: solve the left subtree, visit the node, solve the right subtree.

### 2. `node.val == 0` is not an empty node
- **What happened:** I wrote `if node.val == 0` as the stopping case.
- **Why:** `0` is a valid value in a tree. An empty spot is `None`.
- **How I fixed it:** The base case is `if root is None: return []`.

### 3. Understanding the recursion
- **What happened:** It was hard to see how the calls fit together.
- **Why:** I was trying to follow everything in my head.
- **How I fixed it:** I traced small trees by hand, writing what each call returns.

<details>
<summary>Longer explanation</summary>

```txt
       4
      / \
     2   7
    / \
   1   3

inorder(1) = [1]   inorder(3) = [3]
inorder(2) = [1] + [2] + [3]       = [1, 2, 3]
inorder(4) = [1, 2, 3] + [4] + [7] = [1, 2, 3, 4, 7]
```

</details>

## Final approach
1. If the node is `None`, return `[]`.
2. Get the inorder list of the left subtree.
3. Get the inorder list of the right subtree.
4. Return `left + [root.val] + right`.

## Complexity
- **Time:** O(n), each node once
- **Space:** O(h) for the call stack, O(n) worst case

## Key idea
> Don't memorize the code, memorize the process: base case, then the same rule at every node (Left → Node → Right).

_Imported from my Notion notes._
