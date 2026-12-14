class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        min_len = float('inf')
        left = 0
        s = 0
        for right in range(len(nums)):
            s+=nums[right]
            while s>=target:
                min_len = min(min_len,right-left+1)
                s -=nums[left]
                left+=1
        return 0 if min_len == float('inf') else min_len