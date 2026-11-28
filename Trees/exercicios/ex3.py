# Diameter of Binary Tree
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        children = {}
        def recFill(node, parent):
            if node is None:
                return 
            children.setdefault(node, [])
            for i in [parent, node.left, node.right]:
                if i is None:
                    continue
                children[node].append(i)
            recFill(node.left, node)
            recFill(node.right, node)

        recFill(root, None)
        d=float('-inf')
        def recDiam(node, depth, parent):
            if node is None:
                return depth
            ans = float('-inf')
            for c in children[node]:
                if c == parent:
                    continue
                ans=max(ans,recDiam(c, depth+1, node))
            if ans != float('-inf'):
                return ans
            return depth
            
        for n in children.keys():
            d=max(d,recDiam(n, 0, None))
        return d