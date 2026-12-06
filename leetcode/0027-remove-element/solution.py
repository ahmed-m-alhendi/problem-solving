class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        p = 0
        for i in range(len(nums)):
            if nums[i] == val:
                nums[i] = "_"
            else:
                k += 1
                nums[p] = nums[i]
                p += 1
        return k
