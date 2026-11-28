# Generate Parentheses
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []
        def recParenthesis(word, k, opn):
            if k==0:
                while opn>0:
                    word+=')'
                    opn-=1
                ans.append(word)
            else:
                opn_copy = opn
                word_copy = word
                if opn > 0:
                    opn_copy-=1
                    word_copy+=')'
                    recParenthesis(word_copy,k, opn_copy)
                
                k-=1
                opn+=1
                word+='('
                recParenthesis(word, k, opn)
        recParenthesis('',n,0)
        return ans

