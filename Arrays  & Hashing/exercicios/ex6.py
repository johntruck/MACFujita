# Encode and Decode Strings
class Solution:

    def encode(self, strs: List[str]) -> str:
        ans=""
        for s in strs:
            ans+=s+'~'
        return ans

    def decode(self, s: str) -> List[str]:
        w=''
        ans=[]
        for c in list(s):
            if c == '~':
                ans.append(w)
                w=''
            else:
                w+=c
        return ans