# 4088. Difference Between Peaks and Valleys
class Solution:
    def peakValleyDifference(self, nums: list[int]) -> int:
        p=[]
        v=[]
        for i,n in enumerate(nums):
            if 0 < i < len(nums)-1:
                if n>nums[i-1] and n>nums[i+1]:
                    p.append(n)
                elif n<nums[i-1] and n<nums[i+1]:
                    v.append(n)
        return sum(p)-sum(v)