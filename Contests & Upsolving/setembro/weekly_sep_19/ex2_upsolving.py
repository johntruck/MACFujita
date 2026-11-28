# 4057. Number of Intersecting Interval Pairs II
from bisect import *
class Solution:
    def countIntersectingIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort()
        starts = [i[0] for i in intervals]
        ends = [i[1] for i in intervals]
        ans=0
        for idx,i in enumerate(intervals):
            end1=i[1]
            j = bisect_right(starts, end1,idx)
            k = bisect_right(starts, i[0]-1,idx)

            ans+=j-k-1
            # print(intervals, i, j,k)
        return ans