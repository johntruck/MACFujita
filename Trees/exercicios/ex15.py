# Serialize and Deserialize Binary Tree
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:

    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        arr=[]
        def recStr(node):
            if not node:
                arr.append(None)
                return 
                
            arr.append(node.val)
            arr.append('l')
            recStr(node.left)
            arr.append('r')
            recStr(node.right)
        recStr(root)
        return str(arr)[1:-1].replace(',','')

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        data = data.split(' ')
        self.i = 0
        def recMount():
            if data[self.i]=='None':
                self.i+=1
                return None

            node = TreeNode(int(data[self.i]))
            self.i+=1
            if data[self.i]=="'l'":
                self.i+=1
                node.left = recMount()
                self.i+=1
                node.right = recMount()
            else:
                self.i+=1
                node.right = recMount()
                self.i+=1
                node.left = recMount()
            
            return node
        return recMount()