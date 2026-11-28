# 4113. Game of Divisible Sums
class Solution:
    def maxDifference(self, nums: list[int]) -> int:
        arr=[None]*len(nums)
        nums=list(reversed(nums))
        arr[0]=nums[0]
        if len(nums)>1:
            arr[1]=nums[1]+nums[0]
        for i in range(2, len(nums)):
            s1,s2=float("-inf"),float("-inf")
            if nums[i]%3==0:
                s1=nums[i]-arr[i-1]
            else:
                s1=nums[i]+arr[i-1]
            if (nums[i]+nums[i-1])%3==0:
                s2=nums[i]+nums[i-1]-arr[i-2]
            else:
                s2=nums[i]+nums[i-1]+arr[i-2]
            arr[i]=max(s1,s2)
        # print(arr)
        return arr[-1]