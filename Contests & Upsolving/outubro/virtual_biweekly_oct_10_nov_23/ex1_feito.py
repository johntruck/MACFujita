# 4074. Maximum Product Pair With Target Sum
class Solution:
    def maxProductPair(self, nums: list[int], target: int) -> list[int]:
        best=[float("-inf"),1]
        store=[-1,-1]
        for r in range(1,len(nums)):
            l=0
            # print(nums[l:r+1], store,best)
            while l<r:
                if nums[l]+nums[r]==target and nums[l]!=nums[r]:
                    if nums[l]*nums[r]>=best[0]*best[1]:
                        best=[nums[l],nums[r]]
                        store=[l,r]
                l+=1
        if store[0]!=-1 and nums[store[0]]<nums[store[1]]:
            temp=store[0]
            store[0]=store[1]
            store[1]=temp
        return store