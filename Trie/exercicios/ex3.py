# Word Search II
class TrieNode:
    def __init__(self, c):
        self.children = []
        self.c = c
        self.taken = False

class Trie:
    def __init__(self,max_length,trie):
        self.node_board=None
        self.max_length=max_length
        self.trie=trie
        self.found = set()
    
    def mountBoard(self, board):
        node_board = []
        for i, row in enumerate(board):
            node_row = []
            for j, c in enumerate(row):
                node_row.append(TrieNode(c))
            node_board.append(node_row)

        for i, row in enumerate(board):
            for j, c in enumerate(row):
                node = node_board[i][j]
                if i>0:
                    node.children.append(node_board[i-1][j])
                if i<len(board)-1:
                    node.children.append(node_board[i+1][j])
                if j>0:
                    node.children.append(node_board[i][j-1])
                if j<len(row)-1:
                    node.children.append(node_board[i][j+1])

        self.node_board= node_board
        return self.node_board

    def search(self, curr, length, word):
        if curr.taken:
            return
        if length>self.max_length:
            return
        word+=curr.c
        if self.trie.search(word):
            self.found.add(word)
        elif not self.trie.startsWith(word):
            return

        curr.taken=True
        for node in curr.children:
            if node.taken:
                continue
            self.search(node, length+1, word)
        curr.taken=False
        return

class ActualTrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

class ActualTrie:
    def __init__(self):
        self.root = ActualTrieNode()
    
    def insert(self, word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = ActualTrieNode()
            curr = curr.children[c]
        curr.word = True

    def search(self, word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                return False
            curr = curr.children[c]
        return curr.word

    def startsWith(self, prefix):
        curr = self.root
        for c in prefix:
            if c not in curr.children:
                return False
            curr = curr.children[c]
        return True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = ActualTrie()
        max_length=float("-inf")
        for word in words:
            trie.insert(word)
            max_length=max(max_length,len(word))

        notTrie = Trie(max_length, trie)
        node_board = notTrie.mountBoard(board)

        for row in node_board:
            for node in row:
                notTrie.search(node,0,"")

        ans = []
        for word in notTrie.found:
            ans.append(word)
        return ans