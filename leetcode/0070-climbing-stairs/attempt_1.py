# Attempt 1: plain recursion
# Result: Time Limit Exceeded (21/45, failed at n = 44)
# Why: recalculates the same subproblems, O(2^n)

class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 1
        elif n == 1:
            return 1
        else:
            return self.climbStairs(n - 1) + self.climbStairs(n - 2)
