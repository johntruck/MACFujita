# 4117. Minimum Range After Sum Operations
class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        opt = None
        while True:    
            opt = max(a,b,c)-min(a,b,c)
            if max(a,b,a+b)-min(a,b,a+b)<opt:
                opt=max(a,b,a+b)-min(a,b,a+b)
                idx=0
            if max(a,a+c,c)-min(a,a+c,c)<opt:
                opt=max(a,a+c,c)-min(a,a+c,c)
                idx=1
            if max(b+c,b,c)-min(b+c,b,c)<opt:
                opt=max(b+c,b,c)-min(b+c,b,c)
                idx=2    
            if opt == max(a,b,c)-min(a,b,c):
                break
            elif idx == 0:
                c=a+b
            elif idx == 1:
                b=a+c
            else:
                a=b+c
        return opt
    