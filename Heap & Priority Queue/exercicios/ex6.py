#Task Scheduler
from heapq import *
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        pq,cycle,d,cooldown=[],0,{},[]

        for t in tasks:
            d.setdefault(t,0)
            d[t]+=1

        for k in d.keys():
            heappush(pq,(-d[k],-n-1,k))
        while len(d)>0: 
            # print("comeco",d,pq,cooldown)
            f,c,k=(None,float("inf"), None)

            while len(cooldown)>0 and cycle-cooldown[0][0]>n:
                c,f,k=heappop(cooldown)
                heappush(pq,(f,c,k))
                # print("while",d,pq,cooldown,f,c,k)

            if len(pq)==0:
                cycle+=(n-(cycle-cooldown[0][0]))+1
                # print(cycle)
                while len(cooldown)>0 and cycle-cooldown[0][0]>n:
                    c,f,k=heappop(cooldown)
                    heappush(pq,(f,c,k))
                # print("if interno",d,pq,cooldown,f,c,k)


            f,c,k = heappop(pq)
            d[k]-=1
            if d[k]==0:
                d.pop(k)
            else:
                heappush(cooldown,(cycle,-d[k],k))

            cycle+=1
            # print("fim",d,pq,cooldown,f,c,k)
            # print()
        return cycle