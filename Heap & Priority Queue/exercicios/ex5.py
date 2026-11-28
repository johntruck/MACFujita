# Task Scheduler
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        d={}
        for t in tasks:
            d.setdefault(t,{'freq':0, 'cycle':-n})
            d[t]['freq']+=1
        cycle,remove=0,[]
        while len(d)>0:
            for k in d.keys():
                if cycle-d[k]['cycle']<n:
                    cycle+=n-cycle
                d[k]['freq']-=1
                d[k]['cycle']=cycle
                if d[k]['freq']==0:
                    remove.append(k) 
            for k in remove:
                d.pop(k)                   
            cycle+=1
        return cycle        

print("oi")
s = Solution()
s.leastInterval(tasks=["X","X","Y","Y"], n=2)