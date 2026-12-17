class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        st=[]
        d={}
        for i in nums2:
            while st and i>st[-1]:
                value=st.pop()
                d[value]=i
            st.append(i)
        res=[]
        for i in nums1:
            res.append(d.get(i,-1))
        return res

        