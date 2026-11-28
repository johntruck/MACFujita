# 4120. Count Dominant Elements
class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        if len(nums)==1:
            return 1
        ans=0
        for i in range(len(nums)):
            if i==0:
                if nums[i]>=nums[i+1]:
                    ans+=1
                continue
            if i==len(nums)-1:
                if nums[i]>=nums[i-1]:
                    ans+=1
                continue
            if nums[i]>=(nums[i-1]+nums[i+1])/2:
                ans+=1
        return ans
            