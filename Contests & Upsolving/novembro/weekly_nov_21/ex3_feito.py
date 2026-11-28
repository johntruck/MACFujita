# 4122. Earliest Signal Activation Times
from heapq import *
class Solution:
    def earliestActivationTimes(self, n: int, edges: list[list[int]], requiredSignals: list[int]) -> list[int]:
        neighbors={}
        for i in range(n):
            neighbors[i]=[]
            
        for e in edges:
            neighbors[e[0]].append((e[1], e[2]))
        requiredSignals[0]=1
        ans=[-1]*n
        ans[0]=0
        def bfs(neighbors, start,ans):
            active=set()
            heap=[(0, start)]
            
            while heap:
                item = heappop(heap)
                node = item[1]
                time = item[0]

                if node in active:
                    continue

                requiredSignals[node]-=1
                
                if requiredSignals[node]==0:
                    active.add(node)
                    ans[node]=time
                
                    for neighbor in neighbors[node]:
                        heappush(heap, (time+neighbor[1], neighbor[0]))
            return ans
        bfs(neighbors,0,ans)
        return ans
            