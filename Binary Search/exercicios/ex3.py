# Koko Eating Bananas
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def kCheck(k):
            hrs=0
            for i,n in enumerate(piles):
                hrs+=int(math.ceil(n/k))
            return True if hrs<=h else False
        uppr=max(piles)+1
        lwer=1
        k=(uppr+lwer)//2
        i=0
        while True and not i>100:
            print(k,lwer,uppr, kCheck(k))
            i+=1
            chck = kCheck(k)
            if chck:
                uppr=k
            else:
                lwer=k
            if chck and (k-1==0 or not kCheck(k-1)):
                return k
            k=(uppr+lwer)//2
        return -i