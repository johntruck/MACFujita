# Valid Binary Search Tree
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def recValid(node, parent):
            if not node:
                return (True, float("inf"), float("-inf"))

            l=recValid(node.left, node)
            r=recValid(node.right, node)
            if l[0] and r[0]:
                if node.left:
                    if node.left.val >= node.val:
                        return (False, float("inf"), float("-inf"))
                if node.right:
                    if node.right.val <= node.val:
                        return (False, float("inf"), float("-inf"))
                if l[2] >= node.val:
                    return (False, float("inf"), float("-inf")) 
                if r[1] <= node.val:
                    return (False, float("inf"), float("-inf"))
                return  (True, min(node.val, l[1], r[1]), max(node.val, l[2],r[2]))
            return (False, float("inf"), float("-inf"))
        return recValid(root, None)[0]
            
  