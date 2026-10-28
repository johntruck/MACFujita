# Contains Duplicate
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        repetidos = set()
        for n in nums:
            if n in repetidos:
                return True
            else:
                repetidos.add(n)
        return False