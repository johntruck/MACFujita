# Count Good Nodes in Binary Tree
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from heapq import *
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def recCheck(node,biggest):
            if node is None:
                return 0
            ctr=0
            if biggest is None:
                ctr = 1
                biggest = node.val

            if node.val >= biggest:
                ctr=1
                biggest = node.val
            ctr+=recCheck(node.left, biggest)
            ctr+=recCheck(node.right, biggest)

            return ctr
        return recCheck(root,None)