class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        ma=0
        for i in s:
            if i-1 not in s:
                l = 1
                while i+l in s:
                    l+=1
                ma=max(ma,l)
        return ma

