# 4116. Assign Umbrella on Rainy Days
class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        ans=[]
        bctr,actr=0,0
        for i,n in enumerate(rain):
            if i == len(rain)-1 and n == 1:
                ans.append("Bob")
                continue

            if rain[i] == 1 and rain[i+1] == 1:
                if bctr < actr:
                    ans.append("Bob")
                    bctr+=1
                else:
                    ans.append("Alice")
                    actr+=1
            elif rain[i]==1:
                bctr+=1
                ans.append("Bob")
            else:
                ans.append("None")
        return ans
                