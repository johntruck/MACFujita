# Kth Smallest Integer in BST
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from heapq import *
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        pq=[]
        def func(node):
            if not node:
                return
            heappush(pq, node.val)
            func(node.left)
            func(node.right)
            

        func(root)
        ans=0
        while k>0:
            k-=1
            ans=heappop(pq)
        return ans