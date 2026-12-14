import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        f = Counter(nums)
        largest = heapq.nlargest(k,f.keys(),key=f.get)
        return largest