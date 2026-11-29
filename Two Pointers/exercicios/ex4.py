# Container With Most Water
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l=0
        r=len(heights)-1
        ans=float("-inf")
        while l<r:
            A=min(heights[l],heights[r])*(r-l)
            ans=max(ans,A)
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        return ans