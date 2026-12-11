class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        d = {}
        m = 0
        r = 0
        for i in nums:
            d[i]=d.get(i,0)+1
            if d[i]>m:
                r = i
                m = d[i]
        return r
        