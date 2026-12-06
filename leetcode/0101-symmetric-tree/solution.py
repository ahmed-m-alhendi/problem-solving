class TreeNode:
    # LeetCode defines this class for you; it is here so the tests can run locally.
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:

        def mirror(left: TreeNode | None, right: TreeNode | None) -> bool:
            if left == None and right == None:
                return True
            elif (left == None and right) or (right == None and left):
                return False
            elif left and right:
                if left.val != right.val:
                    return False
                elif mirror(left.left, right.right) and mirror(left.right, right.left):
                    return True
                return False

        if root.left == None and root.right == None:
            return True
        elif root.left == None or root.right == None:
            return False
        else:
            return mirror(root.left, root.right)
