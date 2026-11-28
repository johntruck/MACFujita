# Word Search
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def recSearch(i,j,word):
            if board[i][j][0]:
                return False
            elif len(word)==0:
                return True
            elif board[i][j][1] == word[0]:
                board[i][j][0] = True

                if len(word[1:])==0:
                    return True

                validPositions = []
                if i > 0:
                    validPositions.append([i-1,j])
                if i < len(board)-1:
                    validPositions.append([i+1,j])
                if j > 0:
                    validPositions.append([i,j-1])
                if j < len(board[0])-1:
                    validPositions.append([i,j+1])

                for x,y in validPositions:
                    if recSearch(x,y,word[1:]):
                        return True
            board[i][j][0] = False
            return False

        for i,row in enumerate(board):
            for j,c in enumerate(row):
                board[i][j]=[False, c]

        for i,row in enumerate(board):
            for j,c in enumerate(row):
                if recSearch(i,j,word):
                    return True
        return False