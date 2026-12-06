# Attempt 1: walk through the array
# Result: correct answers, but O(n)
# Why: the problem requires O(log n), which means binary search

class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        if target < nums[0]:
            return 0
        for i in range(len(nums)):
            if nums[i] == target:
                return i
            elif i < (len(nums) - 1):
                if nums[i] < target and nums[i + 1] > target:
                    return i + 1
            else:
                return i + 1
