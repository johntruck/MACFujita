# 4058. Maximum Pulse Value After One Subarray Rotation
class Solution:
    def maxValue(self, nums: List[int]) -> int:
        best_even=0
        best_even_r=[float("inf")]*len(nums)
        best_even_r[0]=0
        best_odd=[float("inf")]*len(nums)
        best_odd[0]=nums[0]
        for r in range(1,len(nums)):
            if r & 1:
                nums[r]*=-1
            
            best_even_r[r]=min(nums[r]+best_odd[r-1], 0)
            best_odd[r]=min(nums[r]+best_even_r[r-1],nums[r])
            best_even=min(best_even, best_even_r[r])
            # print(best_even_r,best_odd,nums)

        return sum(nums)-2*best_even