# Binary Tree Maximum Path Sum
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        def recPathSum(node):
            if node is None:
                return (float('-inf'),float('-inf'))

            tl=recPathSum(node.left)
            tr=recPathSum(node.right)
            s = node.val
            lno=tl[0]
            rno=tr[0]
            l=tl[1]
            r=tr[1]
            return (max(s, lno,rno, l+r+s,r+s,l+s),max(l+s,r+s,s))

        return max(recPathSum(root))
        