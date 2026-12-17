class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []
        path = []
        def backtrack(idx):
            if idx==len(nums):
                res.append(path.copy())
                return
            path.append(nums[idx])
            backtrack(idx+1)
            path.pop()
            backtrack(idx+1)
        backtrack(0)
        return res
        