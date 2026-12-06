# Symmetric Tree

**Source:** LeetCode 101 · **Difficulty:** Easy · **Topics:** Tree, Recursion, DFS · **Solved:** 2026-10-08
**Link:** https://leetcode.com/problems/symmetric-tree/

## Problem
Given the root of a binary tree, return `True` if it is a mirror of itself around its center. Example: `[1, 2, 2, 3, 4, 4, 3] → True`, `[1, 2, 2, null, 3, null, 3] → False`.

## My first observation
My first idea was to traverse the left subtree in normal inorder and the right subtree in reversed inorder, then compare.

## Attempts

### Attempt 1 (idea): Compare traversals of the two sides ❌ Dropped
**Result:** I realized traversal lists don't guarantee the structure is mirrored (same lesson as Same Tree).

### Attempt 2: Recursive `mirror(left, right)` helper ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. Traversal again
- **What happened:** I reached for a traversal before thinking about what "symmetric" means.
- **Why:** Two different shapes can give the same traversal.
- **How I fixed it:** I changed the question to "are these two subtrees mirrors of each other?"

### 2. The function only gets one node
- **What happened:** `isSymmetric(root)` takes one node, but I need to compare two.
- **Why:** Symmetry is about pairs of nodes.
- **How I fixed it:** Write a helper `mirror(left, right)` and start it with `root.left, root.right`.

### 3. Which children to compare
- **What happened:** I had to figure out which children go together.
- **Why:** In a mirror, outer goes with outer and inner with inner.
- **How I fixed it:** Compare `left.left ↔ right.right` and `left.right ↔ right.left`, both must be true.

### 4. "One child means not symmetric" is wrong
- **What happened:** I thought a node with only one child breaks symmetry.
- **Why:** What matters is whether children are in mirrored positions.
- **How I fixed it:** Let the recursion check each pair instead of inspecting the four children by hand.

<details>
<summary>Longer explanation</summary>

```txt
        1
       / \
      3   3
     /     \
    4       4      ← symmetric, even though each 3 has one child
```

</details>

> Note to self: my code reads `root.left` before checking `root`, so it would crash on an empty tree. LeetCode guarantees at least one node, but it's worth knowing.

## Final approach
1. `mirror(left, right)`: both `None` → `True`; one `None` → `False`; different values → `False`.
2. Otherwise return `mirror(left.left, right.right) and mirror(left.right, right.left)`.
3. `isSymmetric` returns `mirror(root.left, root.right)`.

## Complexity
- **Time:** O(n)
- **Space:** O(h)

## Key idea
> Before reaching for a traversal, write down the definition of the property (here: mirror) and turn that into the recursion.

_Imported from my Notion notes._
