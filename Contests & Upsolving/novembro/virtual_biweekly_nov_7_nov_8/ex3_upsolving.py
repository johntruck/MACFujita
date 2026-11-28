# 4104. Count Valid Substrings II
class Solution:
    def countValidSubstrings(self, s: str) -> int:
        a,b,c=-1,-1,-1
        res=0
        for i,l in enumerate(s):
            if l=='a':
                a=i
            elif l=='b':
                b=a
            elif l=='c':
                c=b
            if c!=-1:
                res+=i-c
            else:
                res+=i+1
        return res
