# 4056. Number of Intersecting Interval Pairs I
class Solution:
    def countIntersectingIntervals(self, intervals: list[list[int]]) -> int:
        ctr = 0
        for i, item in enumerate(intervals):
            a = item[0]
            b = item[1]
            print(a,b)
            for j in intervals[i+1:]:
                print(j)
                if j[0] <= a <= j[1] or j[0] <= b <= j[1]:
                    ctr += 1
                elif a <= j[0] and j[1] <= b:
                    ctr += 1
        return ctr