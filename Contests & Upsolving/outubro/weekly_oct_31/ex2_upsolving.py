# 4098. Minimize the Maximum Value of GCD-Connected Array
class Solution:
    def minimumMaxValue(self, n: int, index: int, value: int) -> int:
        p = value
        for i in range(2, math.isqrt(value) + 1):
            if value % i == 0:
                p = i
                break

        if value == 1: 
            return -1 
        if value - p - 2*(index-1)<= 0: 
            return -1
        if index == n-1:
            return value
        
        return value + p -2 +2*(n-1-index) 
        
