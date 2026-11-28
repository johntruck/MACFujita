# Subsets
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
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
        return recSubsets(nums)

