# 4111. Count Consistent Subarrays I
class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        ans=0
        for i,n in enumerate(nums):         
            for j in range(i+1):
                # print(nums[j:i+1])
                m = min(nums[j:i+1])
                btw=127
                for k in range(j,i+1):
                    btw &= nums[k]
                # print("btw",btw)
                if btw == m:
                    # print('True', nums[j:i+1])
                    ans+=1
        return ans