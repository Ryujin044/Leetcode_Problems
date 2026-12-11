class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        l_s = 0
        tot = sum(nums)
        for i in range(len(nums)):
            l_s = sum(nums[:i])
            r_s = tot-l_s-nums[i]
            if l_s == r_s:
                return i
        return -1
        