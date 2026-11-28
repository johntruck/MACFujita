# 4093. Maximize Sum After At Most K Digit Rearrangements
class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        opt=[]
        for i,n in enumerate(nums):
            n_ant=n
            n=str(n)
            n=list(n)
            n.sort(reverse=True)
            n=''.join(n)
            n=int(n)
            diff=n-n_ant
            if n > n_ant:
                opt.append((n, i, diff))
        opt.sort(reverse=True, key= lambda a: a[2])
        s=sum(nums)
        for i in range(k):
            if i > len(opt)-1:
                break
            s+=opt[i][0]
            s-=nums[opt[i][1]]
        # print(opt)
        return s
        # 274