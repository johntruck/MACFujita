# 4102. Count Valid Substrings I
class Solution:
    def countValidSubstrings(self, s: str) -> int:
        l,ctr=0,0
        lastOneChecked=False
        for r in range(l+2,len(s)):
            # print(r,l,r-2,r+1)
            if r-l>=2 and s[r-2:r+1]=='abc':
                ctr+=(1+r-l+1)*(r-l+1)//2-(r-l-1)-3
                if r==len(s)-1:
                    ctr+=3
                    lastOneChecked=True
                l=r-1
        # print(ctr)
        if not lastOneChecked:
            r=len(s)-1
            ctr+=(1+r-l+1)*(r-l+1)//2
        return ctr