# Kth Largest Element in an Array
class Solution:
    # pra lembrar: aparentemente essa questao deveria estar em quick-select
    # n faz sentido estar em heap pq trivializa a questao
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums.sort(reverse=True)
        return nums[k-1]