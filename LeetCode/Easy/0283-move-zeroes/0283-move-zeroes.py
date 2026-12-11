class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        ctr = 0
        while 0 in nums:
            nums.remove(0)
            ctr+=1
        nums.extend([0]*ctr)
        return nums