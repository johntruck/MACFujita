# Daily Temperatures
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        p=[]
        ans=[]
        for i,n in enumerate(reversed(temperatures)):
            # print(p, ans, end=' ')
            reali=len(temperatures)-1-i
            diff=0
            while len(p)>0 and n>=temperatures[p[-1]]:
                p.pop()
            if len(p)>0:
                diff=p[-1]-reali
            p.append(reali)
            ans.append(diff)
            # print('->',p,ans)
        return list(reversed(ans))