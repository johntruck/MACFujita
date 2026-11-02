# Sliding Window Maximum
from heapq import *
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l,ans,maxs,m=0,[],[],(None,-1)
        [heappush(maxs, (-nums[n],n)) for n in range(k)]
        for r in range(l+k-1, len(nums)):
            heappush(maxs, (-nums[r],r))
            # print(maxs,-nums[r],r)
            while m[1] < l or m[0]>-nums[r]:
                m=heappop(maxs)
            ans.append(-m[0])
            l+=1
        return ans