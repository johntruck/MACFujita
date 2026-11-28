# 4092. Binary Digit Score
class Solution:
    def calculateScore(self, a: int, b: int) -> int:
        def toBinary(x):
            s=[]
            while x!=0:
                s.append(str(x%2))
                x=x//2
            return list(reversed(s))
        # print(toBinary(1), toBinary(2), toBinary(3), toBinary(4))

        def countSetBits(s):
            ctr=0
            for c in s:
                if c=='1':
                    ctr+=1
            return ctr

        # print(countSetBits(toBinary(2)), countSetBits(toBinary(3)))

        a=countSetBits(toBinary(a))
        b=countSetBits(toBinary(b))
        if a >= b:
            return a*b
        return b//a