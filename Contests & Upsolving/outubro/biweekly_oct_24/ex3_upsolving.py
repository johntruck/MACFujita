# 4090. Count Magical Substring Pairs I
import bisect
class Solution:
    def countMagicalPairs(self, s: str) -> int:
        r_distinct={}
        for i in range(len(s)):
            con=set()
            ctr=0
            r_distinct.setdefault(i,[])
            for j in range(len(s)-1,i-1,-1):
                if s[j] not in con:
                    ctr+=1
                con.add(s[j])
                r_distinct[i].append(ctr)

        d={}
        for i in range(len(s)):
            d.setdefault(i,[])
            con=set()
            ctr=0
            for j in range(i, len(s)):
                if s[j] not in con:
                    ctr+=1
                con.add(s[j])
                d[i].append(ctr)

        res = 0
        for i in range(0,len(s)-1):
            for j in range(i,len(s)-1):
                target = d[i][j-i]
                l=bisect.bisect_left(d[j+1], target)
                r=bisect.bisect_right(d[j+1], target)

                if not 0 <= l < len(d[j+1]) or d[j+1][l] != target:
                    continue 
                if not 1 <= r <= len(d[j+1]) or d[j+1][r-1] != target:
                    continue
                res+=r-l
                # if r-l>=1:
                #     print("foi", s[i:j+1],s[j+1:], r-l, target)
        return res
                