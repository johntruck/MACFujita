# Group Anagrams
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}
        for s in strs:
            k=str(sorted(s))
            if k not in d:
                d[k]=[s]
            else:
                d[k].append(s)
        ans=[]
        for k in d.keys():
            ans.append(d[k])
        return ans