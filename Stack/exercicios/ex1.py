# Valid Parentheses
class Solution:
    def isValid(self, s: str) -> bool:
        p=[]
        fecha={')':'(','}':'{',']':'['}
        for c in list(s):
            if c not in fecha:
                p.append(c)
            elif len(p)>0 and p[-1]==fecha[c]:
                p.pop()
            else:
                p.append(c)
        if len(p)==0:
            return True
        return False
