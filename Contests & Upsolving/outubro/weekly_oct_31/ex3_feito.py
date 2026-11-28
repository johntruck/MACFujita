# 4099. Minimum Operations to Sort With Locked Indices
class Solution:
    def minOperations(self, nums: list[int], locked: list[int], k: int) -> int:
        def isSortable():
            ctr,s=0,set()
            for i,n in enumerate(nums):
                s.add(n)
                if locked[i]==1:
                    if n!=i+1:
                        ctr+=1
                    else:
                        for i in range(1,i+2):
                            if i not in s:
                                ctr+=1
                                break
                            
            return ctr
#21
        ans=isSortable()
        if ans>k:
            return -1

        for i,n in enumerate(nums):
            idx,maxi=0,float("-inf")
            for j in range(len(nums)-i):
                if maxi<nums[j]:
                    idx=j
                    maxi=nums[j]
            while idx<len(nums)-1 and nums[idx]>nums[idx+1]:
                ans+=1
                temp=nums[idx+1]
                nums[idx+1]=nums[idx]
                nums[idx]=temp
                idx+=1
        return ans