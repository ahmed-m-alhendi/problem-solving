# Merge Two Sorted Lists

**Source:** LeetCode 21 · **Difficulty:** Easy · **Topics:** Linked List · **Solved:** 2026-09-23
**Link:** https://leetcode.com/problems/merge-two-sorted-lists/

## Problem
Given the heads of two sorted linked lists, merge them into one sorted list by relinking the existing nodes, and return its head. Example: `1→2→4` and `1→3→4` give `1→1→2→3→4→4`.

## My first observation
At each step the next node of the answer is the smaller of the two current heads.

## Attempts

### Attempt 1: Dummy node + take the smaller node ✅
**Result:** See `solution.py`.

## Where I got stuck

### 1. What is the dummy node for?
- **What happened:** I wrote `dymmy = ListNode()` but wasn't sure why it was needed.
- **Why:** Without it, the first node of the answer is a special case.
- **How I fixed it:** The dummy is a fake starting point that isn't part of the answer. `current` builds the list after it, and I return `dummy.next`, not `dummy`.

### 2. What happens when one list runs out?
- **What happened:** I wasn't sure whether I had to keep comparing after the loop.
- **Why:** The loop stops as soon as one list is empty.
- **How I fixed it:** The rest of the other list is already sorted and bigger than everything merged so far, so I just attach it with `current.next = list1` (or `list2`).

<details>
<summary>Longer explanation</summary>

```txt
list1: 1 → 3 → 5     list2: 2 → 4 → 6

dummy → 1 → 2 → 3 → 4 → 5     (list2 still has 6)
                        ↑
                     current
attach the rest:  current.next = list2
```

</details>

## Final approach
1. Create `dummy` and point `current` at it.
2. While both lists have nodes, attach the smaller head to `current.next`, move that list forward, then move `current` forward.
3. Attach whatever is left of the other list.
4. Return `dummy.next`.

## Complexity
- **Time:** O(n + m)
- **Space:** O(1), I reuse the existing nodes

## Key idea
> Don't create new nodes. Reuse the existing ones by changing their `next` pointers, and use a dummy head to avoid a special first case.

_Imported from my Notion notes._
