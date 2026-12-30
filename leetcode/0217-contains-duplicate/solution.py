class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        unique_nums = set(nums)  # O(n): repeats are removed
        return len(nums) != len(unique_nums)
