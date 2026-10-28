# Valid Palindrome
class Solution:
    def isPalindrome(self, s: str) -> bool:
        novo=[]
        for i in list(s):
            if i.isalnum():
                novo.append(i.lower())
        a=0
        b=len(novo)-1
        print(novo)
        while(a<b):
            if novo[a]!=novo[b]:
                return False
            a+=1
            b-=1
        return True