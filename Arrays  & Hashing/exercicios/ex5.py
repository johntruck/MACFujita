# Top K Frequent Elements
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for n in nums:
            if n not in d:
                d[n]=1
            else:
                d[n]+=1
        ans=[]
        arr=sorted(list(d.items()),key=lambda i: i[1],reverse=True)
        for i in range(k):
            ans.append(arr[i][0])
        return ans