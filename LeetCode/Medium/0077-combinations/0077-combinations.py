class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        res = []
        path = []
        def backtrack(idx):
            if len(path)==k:
                res.append(path.copy())
            for i in range(idx,n+1):
                path.append(i)
                backtrack(i+1)
                path.pop()
        backtrack(1)
        return res