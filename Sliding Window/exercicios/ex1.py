# Best Time to Buy and Sell Stock
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mins=[]
        mini=101
        maxs=[]
        maxi=-1
        for i,n in enumerate(list(reversed(prices))):
            if n>maxi:
                maxi=n
            mins.append(maxi)
        mins=list(reversed(mins))
        profit=0
        for i,n in enumerate(prices):
            if mins[i]-n>profit:
                profit=mins[i]-n
        return profit