# Combination Sum
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        def recSum(arr, target):
            if len(arr)==0:
                return []
            if len(arr)==1:
                if arr[0]==target:
                    return [[arr[0]]]

            out=[]
            if target-arr[0]<0:
                return []
            if target-arr[0]==0:
                return [[arr[0]]]

            i=0
            while target-arr[0]*i >= 0:
                if target-arr[0]*i == 0:
                    out.extend([[arr[0]]*i])
                else:
                    for r in recSum(arr[1:], target-arr[0]*i):
                        r.extend([arr[0]]*i)
                        out.append(r)
                i+=1

            return out

        return recSum(candidates,target)
                