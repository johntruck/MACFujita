# 4066. Maximum Equal Adjacent Pairs After at Most One Replacement
class Solution:
    def maxEqualAdjacentPairs(self, nums: list[int]) -> int:
        def count_equals():
            ctr = 0
            for i in range(len(nums)-1):
                if nums[i] == nums[i+1]:
                    ctr += 1
            return ctr

        d = {}
        # print(d)
        for i,n in enumerate(nums):
            # print(i,n, nums)
            d1 = d.setdefault(nums[i], {nums[i]:0})
            if i < len(nums)-1:
                if nums[i+1] not in d1:
                    if nums[i+1] != nums[i]:
                        d1[nums[i+1]] = 1
                else:
                    if nums[i+1] != nums[i]:
                        d1[nums[i+1]] += 1
                
            if i > 0:
                if nums[i-1] not in d1:
                    d1[nums[i-1]] = 0
                if nums[i-1] != nums[i]:
                    d1[nums[i-1]] += 1
            # print(d)
                    
        maximo = 0
        for v in d.values():
            m = v[max(v,key=v.get)]
            if maximo < m:
                maximo = m
        return count_equals() + maximo

#2
#2