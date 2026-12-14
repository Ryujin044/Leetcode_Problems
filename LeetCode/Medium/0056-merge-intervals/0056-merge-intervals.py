class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        r = [intervals[0]]
        for i,j in intervals[1:]:
            if i<=r[-1][1]:
                r[-1][1]=max(r[-1][1],j)
            else:
                r.append([i,j])
        return r
        