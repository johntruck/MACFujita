# Construct Binary Tree from Preorder and Inorder Traversal
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.i=0
        def rebuild(l,r):
            if l > r:
                return None

            root = preorder[self.i]
            node = TreeNode(root)
            self.i+=1
            root_i = d[root]
            node.left = rebuild(l,root_i-1)
            node.right = rebuild(root_i+1,r)

            return node
        d={}
        for i,n in enumerate(inorder):
            d[n]=i
        return rebuild(0,len(inorder)-1)