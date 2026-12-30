# Attempt 1: try every pair with two loops
# Result: correct, but slow
# Why I changed it: for each number it searches the rest of the list again, O(n^2).
# A dictionary remembers what I've seen, so one pass is enough (O(n)).

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
