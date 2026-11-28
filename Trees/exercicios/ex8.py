# Binary Tree Level Order Traversal
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans=[]
        def recursiveMount(node,depth):
            if node is None:
                return
            if depth>=len(ans):
                ans.append([])
            ans[depth].append(node.val)
            depth+=1
            recursiveMount(node.left,depth)
            recursiveMount(node.right,depth)
        recursiveMount(root,0)
        return ans

            