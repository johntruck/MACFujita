# Search in Rotated Sorted Array
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def findMin() -> int:
            upr=len(nums)-1
            lwr=0
            i=(upr+lwr)//2
            if len(nums)==1:
                return 0
            while True:
                if i>0 and nums[i]<nums[i-1]:
                    return i
                elif i==0 and nums[i]<nums[-1]:
                    return i
                if upr-lwr==1:
                    return upr
                if nums[i]>nums[upr]:
                    lwr=i
                    i=(upr+lwr)//2
                else:
                    upr=i
                    i=(upr+lwr)//2
        mini=findMin()
        if nums[mini]==target:
            return mini
        if nums[0]>target:
            lwr=mini
            upr=len(nums)-1
        else:
            lwr=0
            upr=mini-1 if mini>0 else len(nums)-1
        if nums[upr]==target:
            return upr
        while True:
            i=(upr+lwr)//2
            print(i, lwr, upr, target, nums[i], nums[lwr], nums[upr])
            if nums[i]==target:
                return i
            elif nums[lwr]==target:
                return lwr
            elif nums[upr]==target:
                return upr
            if upr-lwr<=1:
                return -1
            if nums[i]>target:
                upr=i
            else:
                lwr=i
            


