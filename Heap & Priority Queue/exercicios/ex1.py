# Kth Largest Element in a Stream
from heapq import *
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.pq=[]
        self.k=k
        for i in nums:
            heappush(self.pq, -i)

    def add(self, val: int) -> int:
        heappush(self.pq, -val)
        ans=[]
        for _ in range(self.k):
           ans.append(-heappop(self.pq))
        for i in ans:
            heappush(self.pq,-i)
        return ans[-1]
