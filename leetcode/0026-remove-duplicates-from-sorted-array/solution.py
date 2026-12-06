class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        p = 0
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                p += 1
                nums[p] = nums[i]
        return p + 1
