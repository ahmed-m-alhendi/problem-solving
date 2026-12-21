# Attempt 1: store every customer's wealth in a list, then take max()
# Result: Accepted
# Why I changed it: the list holds m numbers, so it uses O(m) extra space.
# I only need the biggest wealth so far, so one variable is enough (O(1) space).

class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        wealths = []
        for account in accounts:
            wealths.append(sum(account))

        return max(wealths)
