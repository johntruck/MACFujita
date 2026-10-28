# Products of Array Except Self
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        p=1
        zero=0
        for i,n in enumerate(nums):
            if n!=0:
                p*=n
            else:
                zero+=1

        ans=[]
        for i in nums:
            if i!=0 and zero>0:
                ans.append(0)
            elif i!=0:
                ans.append(int(p/i))
            elif zero>1:
                ans.append(0)
            else:
                ans.append(p)
        return ans