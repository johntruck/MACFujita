# Subtree of Another Tree
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def recursiveChecking(p,q):
            if p is None and q is not None:
                return False
            elif q is None and p is not None:
                return False
            elif p is None and q is None:
                return True
            elif p.val!=q.val:
                return False
            elif not recursiveChecking(p.left,q.left) or not recursiveChecking(p.right,q.right):
                return False
            return True
        def rootChecking(node):
            if node is None:
                return False
            if node.val == subRoot.val and recursiveChecking(node,subRoot):
                return True
            if rootChecking(node.left) or rootChecking(node.right):
                return True
            return False
        return rootChecking(root)