# Valid Sudoku
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        def verifyRow(i):
            row=board[i]
            nums=set()
            for n in row:
                if n in nums:
                    return False
                elif n != '.':
                    nums.add(n)
            return True

        def verifyCol(i):
            col=[board[j][i] for j in range(9)]
            nums=set()
            for n in col:
                if n in nums:
                    return False
                elif n != '.':
                    nums.add(n)
            return True      
        
        def verifyBlock(i,j):
            nums=set()
            d={0:1,1:4,2:7}
            x=d[i]
            y=d[j]
            block=[board[y-1][x-1], board[y-1][x], board[y-1][x+1],
                    board[y][x-1], board[y][x], board[y][x+1],
                    board[y+1][x-1], board[y+1][x], board[y+1][x+1]]
            for n in block:
                if n in nums:
                    return False
                elif n != '.':
                    nums.add(n) 
            return True

        for j in range(9):
            if verifyRow(j) == False or verifyCol(j)==False:
                return False
        for i in range(3):
            for j in range(3):
                if verifyBlock(i,j)==False:
                    return False
        print(board)
        return True