# Permutations
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        def recPermute(arr):
            if len(arr)==1:
                return [arr]
            out = []
            for i,n in enumerate(arr):
                clone = arr.copy()
                clone.pop(i)
                rec = recPermute(clone)
                for i in rec:
                    new = [n]
                    new.extend(i)
                    out.append(new)
            return out
        return recPermute(nums)