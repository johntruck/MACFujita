# Evaluate Reverse Polish Notation
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        p=[]
        nums=[str(i) for i in range(0,10)]
        comandos=['+','-','*','/']
        for i in tokens:
            # print(p)
            if i not in comandos:
                p.append(int(i))
            else:
                a=p.pop()
                b=p.pop()
                match i:
                    case '+':
                        p.append(a+b)
                    case '-':
                        p.append(b-a)
                    case '*':
                        p.append(a*b)
                    case '/':
                        p.append(int(b/a))
        return math.floor(p.pop())