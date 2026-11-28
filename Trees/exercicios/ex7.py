# Lowest Common Ancestor in Binary Search Tree
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        pathP=[]
        setQ=set()
        head=root
        while head.val != p.val:
            pathP.append(head)
            if p.val < head.val:
                head=head.left
            else:
                head=head.right
        pathP.append(head)

        head=root
        while head.val != q.val:
            setQ.add(head)
            if q.val < head.val:
                head=head.left
            else:
                head=head.right
        setQ.add(head)
        pathP = list(reversed(pathP))

        for node in pathP:
            if node in setQ:
                return node
            