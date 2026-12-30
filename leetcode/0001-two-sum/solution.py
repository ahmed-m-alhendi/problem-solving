class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}  # number -> its index

        for i, num in enumerate(nums):
            needed = target - num

            if needed in seen:  # check before saving, so num can't pair with itself
                return [seen[needed], i]

            seen[num] = i
