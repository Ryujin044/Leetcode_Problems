class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        res = []
        path = []
        def backtrack(idx):
            xor = 0
            for i in path:
                xor^=i
            res.append(xor)
            for i in range(idx,len(nums)):
                path.append(nums[i])
                backtrack(i+1)
                path.pop()
        backtrack(0)
        return sum(res)
        