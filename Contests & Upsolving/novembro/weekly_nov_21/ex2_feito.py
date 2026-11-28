# 4121. Minimum Cost to Make All Array Elements Equal
class Solution:
    def minCost(self, nums: list[int]) -> int:
        best = float("inf")
        freq={nums[0]:1}
        i = 1
        while i < len(nums)-1:
            l,r=0,0
            # print('novo', i)
            freq.setdefault(nums[i],0)
            freq[nums[i]]+=1
            if freq[nums[i]] != i+1: 
                l=nums[i]*i
            j=i+1
            while j < len(nums) and nums[j]==nums[j-1]:
                # print('j',j)
                i+=1
                j=i+1
            r=(len(nums)-i-1)*nums[i]
            best=min(best,l+r)
            # print(i,l,r)
            i+=1
        return best
            
            