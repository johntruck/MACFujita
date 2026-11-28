# 4067. Longest Subarray With Restricted Pair Sums
class Solution:
    def maxSubarray(self, nums: List[int]) -> int:
        l = 0
        freq = {}
        best = float("-inf")
        for r in range(len(nums)):
            # print(l,r,nums,nums[r],nums[l:r+1],best)
            if r-l+1 < 3:
                freq.setdefault(nums[r],0)
                freq[nums[r]]+=1
                best = max(best, r-l+1)
                continue

            temp = l

            for i in range(l, r):
                while nums[i]+nums[r] in freq and freq[nums[i]+nums[r]]>0:
                    freq[nums[l]]-=1
                    l+=1
                    # print('aqui-2',i)
                    if l > i:
                        break

                if nums[i]>= nums[r]:
                    continue 

                while nums[r]-nums[i] in freq and freq[nums[r]-nums[i]]>0:
                    if l > i:
                        break

                    # print('aqui-1')
                    if nums[r]-nums[i]==nums[i] and freq[nums[i]]==1:
                        break
                    # print('aqui')
                    freq[nums[l]]-=1
                    l+=1

                    if l > i:
                        break
                        
            best=max(best, r-l+1)
            freq.setdefault(nums[r],0)
            freq[nums[r]]+=1


            # print(l,r,nums,nums[r], temp, r-l+1,best, nums[l:r+1])

        return best