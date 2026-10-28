# Search a 2D Matrix
import bisect
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        arr=[]
        for row,a in enumerate(matrix):
            for col,_ in enumerate(a):
                arr.append(matrix[row][col])
        i=bisect.bisect_left(arr,target) 
        if i>=len(arr) or arr[i]!=target:
            return False
        return True