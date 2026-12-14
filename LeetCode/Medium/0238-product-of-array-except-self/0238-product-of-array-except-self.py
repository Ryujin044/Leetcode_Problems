class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        r = [1]*len(nums)
        prefix = 1
        for i in range(len(nums)):
            r[i]=prefix
            prefix*=nums[i]
        suffix = 1
        for j in range(len(nums)-1,-1,-1):
            r[j]*=suffix
            suffix*=nums[j]
        return r

        