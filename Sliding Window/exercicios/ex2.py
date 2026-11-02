# Longest Substring Without Repeating Characters
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        wndw=set()
        L = 0
        ctr=0
        mxm=0
        nums=list(s)
        for R in range(len(nums)):
            while nums[R] in wndw:
                wndw.remove(nums[L])
                ctr-=1
                L+=1
            wndw.add(nums[R])
            ctr+=1
            if ctr>mxm:
                mxm=ctr
        return mxm