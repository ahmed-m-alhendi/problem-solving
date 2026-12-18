class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        max_wealth = 0  # safe start: every amount is at least 1, so any real wealth beats 0
        for account in accounts:
            wealth = sum(account)  # O(n): sum loops over the row
            if wealth > max_wealth:
                max_wealth = wealth
        return max_wealth
