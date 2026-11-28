# 4112. Maximize Score After Zeroing Subtrees
class Solution:
    def maxScore(self, parent: list[int], op: list[int], score: list[int]) -> int:
        children = {}
        sums = {}
        for i in range(len(parent)):
            children.setdefault(i,set())
            sums.setdefault(i,0)
        for i, n in enumerate(parent):
            if i == 0:
                continue
            children[n].add(i)
        def calcSums(node):
            sums[node]+=score[node]
            for c in children[node]:
                sums[node]+=calcSums(c)
            return sums[node]

        #-3

        calcSums(0)

        def recMax(node):
            new_sum = score[node]

            if op[node]==0:
                worst=float("inf")
                for c in children[node]:
                    s=recMax(c)
                    new_sum+=s
                    worst=min(worst,s)
                if len(children[node])==0 or worst > 0:
                    return new_sum
                else:
                    new_sum-=worst
            else:
                worst=float("inf")
                for c in children[node]:
                    s=recMax(c)
                    new_sum+=s
                    worst=min(worst,s)
                if len(children[node])>0:
                    new_sum-=worst
                    
            return new_sum
        return recMax(0)