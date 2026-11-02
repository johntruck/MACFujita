# 3Sum
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        c=set()
        for i,n in enumerate(nums[:-2]):
            l,r=i+1,len(nums)-1
            # print(nums,i,l,r,c)
            while l<r:
                s=nums[l]+nums[r]+n
                if s>0:
                    r-=1
                elif s<0:
                    l+=1
                else:
                    c.add(tuple(sorted([nums[l],nums[r],n])))
                    l+=1
                    r-=1
                # print(nums,i,l,r,c,s)
        ans=[]
        for tri in c:
            ans.append(list(tri))
        return ans