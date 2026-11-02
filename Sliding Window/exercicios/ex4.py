# Permutation in String
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        L = 0
        w={}

        def isAllZeroes():
            for v in w.values():
                if v != 0:
                    return False
            return True

        k=len(s1)
        for i in list(s1):
            if i not in w:
                w[i]=0
            w[i]+=1

        for R in range(len(list(s2))):
            print(w, L, R, isAllZeroes())
            if R-L+1 > k:
                if s2[L] in w:
                    w[s2[L]]+=1
                L+=1

            if s2[R] in w:
                w[s2[R]]-=1
                
            if isAllZeroes():
                return True
        return False
