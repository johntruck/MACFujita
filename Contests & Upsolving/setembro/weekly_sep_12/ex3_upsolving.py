# 4054. Count Shadow Pairs I
class Solution:
    def shadowPairs(self, nums: list[int]) -> int:
        st = []
        ans = 0
        for i,n in enumerate(nums):
            # print(n, st, ans)
            total = 0 
            while st and n<st[-1][0]:
                st.pop()
            
            if st:
                if st[-1][0]==n:
                    ans+= st[-1][1]
                    st.append([n,st[-1][1]])
                else:
                    ans += len(st)
                    total = len(st)
                    st.append([n,total])
            else:
                st.append([n,total])
        return ans