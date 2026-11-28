# 4063. Longest Subarray Divisible by K with At Most One Negation I
def sum(nums, s, e):
    res=0
    for i in range(s,e):
        res+=nums[i]
    return res

def isValid(nums, soma, temp,k,l,r):
    if soma%k==0:
        return True
    if l==r:
        return False

    d=soma%k
    if soma%k > 0:
        u = k-(soma%k)
    else:
        u = -k+(soma%k)
    # print(u,d)
    if d in temp and temp[d]>0:
        return True
    if -u in temp and temp[-u]>0:
        return True
    return False


class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        N=len(nums)
        best=float("-inf")
        freq={}
        for r in range(N):
            # print(nums[:r+1])
            l=0
            n=nums[r]
            freq.setdefault((2*n)%k,0)
            freq[(2*n)%k]+=1
            soma=sum(nums,0,r+1)

            temp=freq.copy()
            while l<=r and not isValid(nums, soma, temp,k,l,r):
                soma-=nums[l]
                temp[(2*nums[l])%k]-=1
                l+=1
            
            best=max(best, r-l+1)
        return best


