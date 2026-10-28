# Design Add and Search Word Data Structure
class WordDictionary:
    class Node:
        def __init__(self):
            self.chld={}
            self.end=False

    def __init__(self):
        self.root=self.Node()

    def addWord(self, word: str) -> None:
        cur=self.root
        for i,c in enumerate(word):
            if c not in cur.chld:
                cur.chld[c]=self.Node()
            cur=cur.chld[c]
        cur.end=True

    def aux_search(self, cur: Node, word: str) -> bool:
        for i,c in enumerate(word):
            # print(i,c,cur.chld.items(),word)
            if c=='.':
                if len(cur.chld)==0:
                    return False
                for chld in cur.chld.values():
                    if len(word[i:])==1:
                        if chld.end==True:
                            return True
                        continue
                    elif self.aux_search(chld,word[i+1:]):
                        return True
                return False
            else:
                if c not in cur.chld:
                    return False
                cur=cur.chld[c]
        return cur.end

    def search(self, word: str) -> bool:
        cur=self.root
        return self.aux_search(cur,word) 