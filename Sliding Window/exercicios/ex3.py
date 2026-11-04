# Longest Repeating Character Replacement
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l=0
        freq={s[l]:1}
        most_freq=float("-inf")
        ans=1
        for r in range(1,len(list(s))):
            if s[r] not in freq:
                freq[s[r]]=0
            freq[s[r]]+=1
            if freq[s[r]]>most_freq:
                most_freq=freq[s[r]]
            while (r-l+1)-most_freq>k:
                print(l,r,most_freq)
                freq[s[l]]-=1
                l+=1
            ans=max(ans,r-l+1)
        return ans