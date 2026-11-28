# Palindrome Partitioning
class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def isPalindrome(word):
            l=0
            r=len(word)-1
            while l<r:
                if word[l]!=word[r]:
                    return False
                l+=1
                r-=1
            return True

        words=[]
        ans=[]
        def recPart(word, s,size,len_s):
            if len(s)==0:
                if size==len_s:
                    ans.append(words.copy())
                return
            
            word+=s[0]
            if isPalindrome(word):
                words.append(word)
                size+=len(word)
                recPart('',s[1:],size,len_s)
                size-=len(word)
                words.pop()
            recPart(word,s[1:],size,len_s)
        recPart('',s,0,len(s))
        return ans

            
            

            