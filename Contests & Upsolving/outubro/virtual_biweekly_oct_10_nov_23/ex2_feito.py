# 4075. Longest Resilient Subarray I
class Solution:
    def resilientSubarray(self, nums: list[int], k: int) -> int:
        best=float("-inf")
        for r in range(len(nums)):
            l=r
            soma=nums[r]
            freq={soma%k:1}
            while l>=0:
                if soma%k in freq and freq[soma%k]==r-l+1:
                    best=max(r-l+1,best)
                l-=1
                if l < 0:
                    break
                soma+=nums[l]
                freq.setdefault(nums[l]%k,0)
                freq[nums[l]%k]+=1
                if len(freq)>1:
                    break
                
            # print('best',best)
        return best