# 4097. Minimum Value of Merged Integers
class Solution:
    def minMergedInteger(self, nums: list[int]) -> int:
        l=0
        r=1
        mini=float("inf")
        for i in range(len(nums)//2):
            n=str(nums[l])+str(nums[r])
            n=int(n)
            mini=min(mini,n)
            l+=2
            r+=2
        return mini