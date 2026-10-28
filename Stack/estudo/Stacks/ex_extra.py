# Baseball Game
class Solution:
    def calPoints(self, operations: List[str]) -> int:
        p=[]
        i=0
        for o in operations:
            print(p)
            print(o)
            match o:
                case '+':
                    l2 = p[i-2] if i >= 2 else 0
                    l1 = p[i-1] if i >= 1 else 0
                    p.append(l1+l2)
                    i+=1
                case 'D':
                    p.append(p[i-1]*2)
                    i+=1
                case 'C':
                    p.pop()
                    i-=1
                case _:
                    p.append(int(o))
                    i+=1
        print(p)
        return sum(p)