# Combination Sum II
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        freq={}
        for n in candidates:
            freq.setdefault(n,0)
            freq[n]+=1

        while len(candidates)>0 and candidates[-1]>target:
            candidates.pop()
        i = len(candidates)
        uniques=set()
        while i>0 and candidates[i-1]*2>target:
            uniques.add(candidates[i-1])
            i-=1
        candidates=candidates[:i]
        candidates.extend(uniques)
        candidates.sort()
        paths=set()
        def recSum(arr, target, path):
            if len(arr)==0:
                return []
            if len(arr)==1:
                if arr[0]==target:
                    return [[arr[0]]]

            if target-arr[0]<0:
                return []
            if target-arr[0]==0:
                return [[arr[0]]]
            temp=path
            out  = []
            path += tuple([arr[0]])
            if path not in paths:
                for r in recSum(arr[1:], target-arr[0], path):
                    r.append(arr[0])
                    out.append(r)
                paths.add(path)

            out += recSum(arr[1:], target, temp)

            return out


        s = set()
        for r in recSum(candidates, target, ()):
            s.add(tuple(r))

        ans=[]
        for v in s:
            ans.append(list(v))

        return ans
                