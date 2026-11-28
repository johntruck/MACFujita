# Letter Combinations of a Phone Number
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        d={
            '2':['a','b','c'],
            '3':['d','e','f'],
            '4':['g','h','i'],
            '5':['j','k','l'],
            '6':['m','n','o'],
            '7':['p','q','r','s'],
            '8':['t','u','v'],
            '9':['w','x','y','z'],
        }

        def recComb(word):
            if len(word)==0:
                return []

            dgt = word[0]
            rec = recComb(word[1:])
            out = []
            for c in d[dgt]:
                if len(rec)==0:
                    out.append(c)
                for r in rec:
                    out.append(c + r)
            return out
        return recComb(digits)
             