# Longest Consecutive Sequence
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        maximo, ctr = 0,0
        for i,n in enumerate(nums):
            if i>0 and nums[i-1]==n:
                continue
            if ctr==0:
                ctr=1
            elif ctr>0 and nums[i-1]==n-1:
                ctr+=1
            else:
                ctr=1
            if maximo<ctr:
                maximo=ctr
        return maximo   