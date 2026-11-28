# 4094. Count Frequency Staircase Subarrays I
from bisect import *
class Solution:
    def countStaircase(self, nums: list[int]) -> int:
        ans=0
        for i in range(len(nums)):
            position={}
            freq={}
            k = 1
            bad = 0

            for j in range(i,len(nums)):
                freq.setdefault(nums[j],0)

                if freq[nums[j]] == 0:
                    position[nums[j]]=k
                    k+=1
                
                if freq[nums[j]] > 0 and freq[nums[j]] != position[nums[j]]:
                    bad-=1

                freq[nums[j]]+=1

                if freq[nums[j]]!=position[nums[j]]:
                    bad+=1

                if bad==0:
                    ans+=1
        return ans 