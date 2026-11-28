# Subsets II
class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        s=set()
        nums.sort()
        def recSubsets(arr):
            if len(arr)==0:
                return [[]]
            n=arr[0]
            out = []
            rec = recSubsets(arr[1:])
            for r in rec:
                out.append(r.copy())
                r.append(n)
                out.append(r)
            return out
        for i in recSubsets(nums):
            s.add(tuple(i))
        ans=[]
        for i in s:
            ans.append(list(i))
        return ans

