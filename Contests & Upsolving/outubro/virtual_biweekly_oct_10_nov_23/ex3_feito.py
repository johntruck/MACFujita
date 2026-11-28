# 4076. Longest Resilient Subarray II
class Solution:
    def resilientSubarray(self, nums: list[int], k: int) -> int:
        for i in range(len(nums)):
            nums[i]=nums[i]%k
        soma=nums[0]%k
        best=1
        l=0
        for r in range(1,len(nums)):
            if nums[r]!=nums[r-1]:
                l=r
                soma=0
            soma+=nums[r]
            soma=soma%k
            if soma==nums[r]:
                best=max(best,r-l+1)
        return best
                
        