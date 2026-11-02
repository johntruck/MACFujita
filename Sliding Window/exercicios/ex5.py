# Minimum Window Substring
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0
        sc, tc = [0]*52,[0]*52

        if len(t)>len(s):
            return ""

        def idx(c):
            if 0<= ord(c)-ord('a') < 26:
                # print(ord(c)-ord('a'))
                return ord(c)-ord('a')
            else:
                return ord(c)-ord('A')+26

        for c in t:
            tc[idx(c)]+=1
        for c in s[:len(t)]:
            sc[idx(c)]+=1

        ln=float("inf")
        matches= sum([1 for c in range(52) if sc[c]>=tc[c]])
        ans=""
        if matches==52:
            ans=s
        # print(s[l:len(t)], matches, sc[l:len(t)], tc)
        r=len(t)
        for r in range(len(t), len(s)):
            while matches==52:
                temp=ln
                ln = min(ln, r-l+1)
                if ln<temp:
                    ans=s[l:r]
                # print(ans)
                idxc=idx(s[l])
                sc[idxc]-=1
                l+=1
                if sc[idxc]<tc[idxc]:
                    matches-=1

            idxc=idx(s[r])
            sc[idxc]+=1
            if sc[idxc]-1 < tc[idxc] and sc[idxc]>=tc[idxc]:
                matches+=1       
            # print(s[l:r+1], matches, sc[l:r+1], tc) 
        while matches==52 and l<=r:
            temp=ln
            ln = min(ln, r-l+1)
            if ln<temp:
                ans=s[l:r+1]
            idxc=idx(s[l])
            sc[idxc]-=1
            l+=1
            if sc[idxc]<tc[idxc]:
                matches-=1
        return ans