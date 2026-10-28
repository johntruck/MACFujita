# Remove Duplicates From Sorted Array
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        s=set()
        idx=0
        for i,n in enumerate(nums):
            if n not in s:
                s.add(n)
                nums[idx]=n
                idx+=1   
        return idx
