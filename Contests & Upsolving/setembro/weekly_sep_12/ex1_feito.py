# 4052. Cyclically Shift Rows and Columns
class Solution:
    def cyclicShift(self, n: int, grid: list[list[int]], rowShift: list[int], colShift: list[int]) -> list[list[int]]:
        nova = [[0 for i in range(n)] for i in range(n)]
        nova2 = [[0 for i in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(n):
                y = (j - rowShift[i] + n) % n
                nova[i][y] = grid[i][j]
        for j in range(n):
            for i in range(n):
                x = (i - colShift[j] + n) % n
                nova2[x][j] = nova[i][j]
                
        return nova2