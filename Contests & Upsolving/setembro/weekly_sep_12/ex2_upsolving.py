# 4053. Minimum Operations to Make Every Element Palindromic
from bisect import bisect_left
odd,even=[],[]
for i in range(1,int(100000)):
    s=str(i)
    odd_len=int(s+s[-2::-1])
    even_len=int(s+s[-1::-1])

    if odd_len%2!=0:
        odd.append(odd_len)
    else:
        even.append(odd_len)
    
    if even_len%2!=0:
        odd.append(even_len)
    else:
        even.append(even_len)
    
odd.sort()
even.sort()

class Solution:

    def minOperations(self, nums: list[int]) -> int:

        ans=0
        for n in nums:
            best=float("inf")
            arr = None
            if n%2==0:
                arr=even
            else:
                arr=odd
            i=bisect_left(arr,n)

            if i < len(arr):
                best=min(best, arr[i]-n)
            if i > 0:
                best=min(best,n-arr[i-1])
            
            ans+=best//2
        return ans 