class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        c = 0
        l = None
        for i in nums:
            if c==0:
                l=i
            if i == l:
                c+=1
            else:
                c-=1
        return l
        