# Implement Trie (Prefix Tree)
class PrefixTree:
    class Node:
        def __init__(self):
            self.chld={}
            self.end=False
    def __init__(self):
        self.root=self.Node()

    def insert(self, word: str) -> None:
        cur = self.root
        for i,c in enumerate(word):
            if c not in cur.chld:
                cur.chld[c]=self.Node()
            cur = cur.chld[c]
        cur.end=True

    def search(self, word: str) -> bool:
        cur = self.root
        for i,c in enumerate(word):
            if c not in cur.chld:
                return False
            cur = cur.chld[c]
        return cur.end

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for i,c in enumerate(prefix):
            if c not in cur.chld:
                return False
            cur = cur.chld[c]
        if cur.end == True:
            return True
        if len(cur.chld)>0:
            return True
        return False
        