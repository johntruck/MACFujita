# Car Fleet
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        ans=0
        last_time=-1
        d={}
        for i in range(len(position)):
            d[position[i]]=speed[i]
        position.sort()

        while(len(position)>0):
            c=position.pop()
            time=(float(target-c))/float(d[c])

            if time>last_time:
                ans+=1
                last_time=time

        return ans