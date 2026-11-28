# N-Queens
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board=[]
        for row in range(n):
            row = ['.'*n]
            board.append(row)
        queens, ans = [], []
        def isValidSquare(i, j):
            for q in queens:
                if i == q[0] or j == q[1]:
                    return False
                if i-q[0]==j-q[1]:
                    return False
                if i-q[0]==-(j-q[1]):
                    return False
            return True

        def recQueen(i):
            if i >= n:
                out = []
                for row in range(n):
                    word=''
                    for col in range(n):
                        pos = (row, col)
                        if queens[row] == pos:
                            word+= 'Q'
                        else:
                            word+='.'
                    out.append(word)
                ans.append(out)
                return 
        
            for j in range(n):
                if isValidSquare(i,j):
                    queens.append((i,j))

                    recQueen(i+1)

                    queens.pop()

        recQueen(0)
        print(ans)
        return ans