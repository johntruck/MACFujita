# Binary Tree Right Side View
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        ans=[]
        def recursiveMount(node,depth):
            if node is None:
                return
            if depth>=len(ans):
                ans.append(node.val)
            depth+=1
            recursiveMount(node.right,depth)
            recursiveMount(node.left,depth)
        recursiveMount(root,0)
        return ans
