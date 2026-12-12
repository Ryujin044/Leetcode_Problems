class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height)-1
        m = 0
        while left<right:
            h = min(height[left],height[right])
            b = right-left
            a = h*b
            m = max(m,a)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return m

        