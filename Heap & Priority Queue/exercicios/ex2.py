# Last Stone Weight
from heapq import *
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones=[-s for s in stones]
        heapify(stones)
        while len(stones)>1:
            a,b=heappop(stones),heappop(stones)
            if a!=b:
                heappush(stones,-(max(-a,-b)-min(-a,-b)))
        if len(stones)==0:
            return 0
        return -stones[-1]