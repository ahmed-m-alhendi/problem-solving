class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count = 0
        for num in nums:
            if len(str(num)) % 2 == 0:  # at most 6 digits, so this is constant work
                count += 1
        return count
