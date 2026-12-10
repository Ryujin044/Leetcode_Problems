class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum = nums[0]
        sum_until_present= nums[0]
        for i in range(1,len(nums)):
            sum_until_present = max(nums[i],sum_until_present+nums[i])
            max_sum = max(max_sum, sum_until_present)
        return max_sum

        