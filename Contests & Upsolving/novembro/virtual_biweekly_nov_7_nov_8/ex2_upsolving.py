# 4103. Remove Elements by Type and Color
class Solution:
    def canRemoveAll(self, types: list[int], colors: list[int], groupSize: list[int]) -> bool:
        s = []
        for t,c in zip(types, colors):
            if s and s[-1][:2]==(t,c):
                s.append((t,c,s[-1][2]+1))
            else:
                s.append((t,c,1))
            
            if s[-1][2]==groupSize[s[-1][0]]:
                for i in range(groupSize[s[-1][0]]):
                    s.pop()

        return not s