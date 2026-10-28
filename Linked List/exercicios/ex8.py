# Find the Duplicate Number
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        s=set()
        for i,n in enumerate(nums):
            if n in s:
                return n
            else:
                s.add(n)