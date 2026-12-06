# Attempt 1: compare the inorder traversals of both trees
# Result: Wrong Answer
# Why: inorder loses the structure, e.g. [1, None, 2] and [1, 2] both give [1, 2]

def inorderTraverse(root):
    if root == None:
        return []
    left = inorderTraverse(root.left)
    right = inorderTraverse(root.right)
    return left + [root.val] + right


class Solution:
    def isSameTree(self, p, q) -> bool:
        if inorderTraverse(p) == inorderTraverse(q):
            return True
        return False
