# Balanced Binary Tree
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        heights={None:0}
        def recursiveDepth(node,depth):
            if node is None:
                return depth
            depth+=1
            max_depth=max(recursiveDepth(node.left,depth),recursiveDepth(node.right,depth))
            heights[node]=max_depth-depth+1
            return max_depth
        recursiveDepth(root,0)
        # print(root)
        print(heights)
        def recursiveChecking(node):
            if node is None:
                return True
            # print(node.val,end=' ')
            # if node.left is not None:
            #     # print(heights[node.left],end=' ')
            # if node.right is not None:
                # print(heights[node.right])
            if abs(heights[node.left]-heights[node.right])>1:
                return False
            if not recursiveChecking(node.left) or not recursiveChecking(node.right):
                return False
            # print()
            # print('fim',node.val)
            return True
        return recursiveChecking(root)
            