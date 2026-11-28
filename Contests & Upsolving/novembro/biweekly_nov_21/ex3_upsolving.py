# 4118. Minimum Operations to Make Mountain Array I 
class Solution:
    def minOperations(self, nums: list[int]) -> int:
        if len(nums)<3:
            return -1

        maxV = max(nums)+len(nums)
        L = [[float("inf")]*(maxV+1) for _ in range(len(nums))]
        R = [[float("inf")]*(maxV+1) for _ in range(len(nums))]

        for v in range(1,maxV+1):
            L[0][v] = abs(v - nums[0])

        for v in range(1,maxV+1):
            R[len(nums)-1][v] = abs(v - nums[len(nums)-1])

        for i in range(1, len(nums)):
            past_min = float("inf")
            for v in range(1, maxV+1):
                if past_min < float("inf"):
                    L[i][v] = abs(v - nums[i]) + past_min
                if L[i-1][v] < past_min:
                    past_min = L[i-1][v]

        for i in range(len(nums)-2, -1,-1):
            past_min = float("inf")
            for v in range(1, maxV+1):
                if past_min < float("inf"):
                    R[i][v] = abs(v-nums[i]) + past_min
                if R[i+1][v] < past_min:
                    past_min = R[i+1][v]

        best=float("inf")
        for i in range(1,len(nums)-1):
            for v in range(1, maxV+1):
                best=min(best, L[i][v]+R[i][v]-abs(nums[i]-v))
        return best
        

        