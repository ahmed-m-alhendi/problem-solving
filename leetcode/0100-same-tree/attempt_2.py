# Attempt 2: compare nodes directly, but only checked "both None"
# Result: AttributeError: 'NoneType' object has no attribute 'val'
# Why: when only one of p, q is None, the code still reads p.val and q.val

class Solution:
    def isSameTree(self, p, q) -> bool:
        if p == None and q == None:
            return True
        elif p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
