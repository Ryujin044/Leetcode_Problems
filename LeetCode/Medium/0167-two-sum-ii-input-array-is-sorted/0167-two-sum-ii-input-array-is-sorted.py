class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        p1 = 0
        p2 = len(numbers)-1
        while p1<p2:
            if numbers[p1]+numbers[p2]==target:
                return [p1+1,p2+1]
                break
            elif numbers[p1]+numbers[p2]>target:
                p2-=1
            else:
                p1+=1

        