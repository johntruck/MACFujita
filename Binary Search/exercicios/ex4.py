# Find Minimum in Rotated Sorted Array
class Solution:
    def findMin(self, nums: List[int]) -> int:
        upr=len(nums)-1
        lwr=0
        i=(upr+lwr)//2
        if len(nums)==1:
            return nums[0]
        while True:
            print(i,lwr,upr)
            if i>0 and nums[i]<nums[i-1]:
                return nums[i]
            elif i==0 and nums[i]<nums[-1]:
                return nums[i]
            if upr-lwr==1:
                return nums[upr]
            if nums[i]>nums[upr]:
                lwr=i
                i=(upr+lwr)//2
            else:
                upr=i
                i=(upr+lwr)//2


        