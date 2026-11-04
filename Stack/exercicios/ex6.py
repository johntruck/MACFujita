# Largest Rectangle In Histogram
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack,A,areas,areas2=[],float('-inf'),[],[]
        for i,h in enumerate(heights):
            l,r=i,i
            while len(stack)>0 and h<=heights[stack[-1]]:
                stack.pop()
            if len(stack)==0:
                l=-1
            else:
                l=stack[-1]
            stack.append(i)
            if l==r:
                area=h
            else:
                area=h*(r-l)
            areas.append(area)
        stack=[]
        for i,h in enumerate(reversed(list(heights))):
            l,r=i,i
            while len(stack)>0 and h<=heights[len(heights)-1-stack[-1]]:
                stack.pop()
            if len(stack)==0:
                l=-1
            else:
                l=stack[-1]
            stack.append(i)
            if l==r:
                area=h
            else:
                area=h*(r-l)
            areas2.append(area)
        areas2=list(reversed(areas2))
        for i in range(len(areas)):
            A=max(A,areas[i]+areas2[i]-heights[i])
        return A
