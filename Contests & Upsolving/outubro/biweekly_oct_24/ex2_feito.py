# 4089. Count Subarrays With Loose Bounds
class Solution:
    def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
        c=[]
        ctr=0
        # print(c, ctr)
        for i,n in enumerate(nums):
            if minK <= n <= maxK:
                ctr+=1
            else:
                if ctr>0:
                    c.append(ctr)
                ctr=0
            if i==len(nums)-1 and ctr>0:
                c.append(ctr)
            # print(c,ctr)
        def calculat(x):
                return int((x+1)*x/2)
        return sum([calculat(i) for i in c])
        # 6
            