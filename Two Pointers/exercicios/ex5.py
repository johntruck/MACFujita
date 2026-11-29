# Trapping Rain Water
class Solution:
    def trap(self, height: List[int]) -> int:
        mx=float("-inf")
        pmxs,smxs=[],[]
        for i,h in enumerate(height):
            if h>mx:
                mx=h
            pmxs.append(mx)
        mx=float("-inf")
        for i,h in enumerate(list(reversed(height))):
            if h>mx:
                mx=h
            smxs.append(mx)
        smxs=list(reversed(smxs))
        # print(pmxs,smxs)
        water=0
        for i,h in enumerate(height):
            mn=min(smxs[i],pmxs[i])
            if mn<h:
                water+=0
            else:
                water+=mn-h
        return water

