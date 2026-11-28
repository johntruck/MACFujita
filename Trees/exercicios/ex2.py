# Maximum Depth of Binary Tree
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        max_depth=float("-inf")
        def recursiveDepth(node,depth):
            if node is None:
                return depth
            depth+=1
            return max(recursiveDepth(node.left,depth),recursiveDepth(node.right,depth))
        return recursiveDepth(root,0)