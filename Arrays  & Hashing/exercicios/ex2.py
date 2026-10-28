# Two Sum
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        arr = sorted(nums)
        a = 0
        b = len(arr)-1

        while arr[a]+arr[b]!=target:
            if arr[a]+arr[b] > target:
                b-=1
            else:
                a+=1

        goal = arr[a]
        for i in range(len(nums)):
            if nums[i] == goal:
                a = i
                break
        goal = arr[b]
        for i in range(len(nums)):
            if nums[i] == goal and i != a:
                b = i
                break

        return sorted([a,b])