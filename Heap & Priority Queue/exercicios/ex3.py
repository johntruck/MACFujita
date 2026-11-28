# K Closest Points to Origin
from math import sqrt
from heapq import *
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        d,ans=[],[]
        for x,y in points:
            heappush(d,(sqrt(x**2+y**2), [x,y]))
        for _ in range(k):
            ans.append(heappop(d)[1])
        return ans