# Find Median From Data Stream
from heapq import *
class MedianFinder:

    def __init__(self):
        self.arr=[]
        self.sorted=False

    def addNum(self, num: int) -> None:
        self.arr.append(num)
        self.sorted=False

    def findMedian(self) -> float:
        if not self.sorted:
            self.arr.sort()
            self.sorted=True
        if len(self.arr)%2==0:
            return (self.arr[len(self.arr)//2]+self.arr[len(self.arr)//2-1])/2
        else:
            return self.arr[len(self.arr)//2]