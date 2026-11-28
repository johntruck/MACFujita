# Design Binary Search Tree
class TreeMap:
    class TreeNode():
        def __init__(self,left=None,right=None,key=None,val=None,parent=None):
            self.left = left
            self.right = right
            self.key = key
            self.val = val
            self.parent = parent

    def __init__(self):
        self.root = None
        self.min = float("inf")
        self.max = float("-inf")
    
    def insert_aux(self, node, key, val, parent):
        if not node:
            return self.TreeNode(key=key,val=val,parent=parent)
        
        if key < node.key:
            node.left = self.insert_aux(node.left, key, val, parent=node)
        elif key > node.key:
            node.right = self.insert_aux(node.right, key, val, parent=node)
        else:
            node.val = val
        return node

    def insert(self, key: int, val: int) -> None:
        if self.root is None:
            self.root = self.TreeNode(key=key,val=val)
            return

        if key is None:
            return None

        self.insert_aux(self.root, key, val, None)
        
    def getAux(self, node, key):
        if not node:
            return -1
        
        if node.key == key:
            return node.val
        elif key < node.key:
            return self.getAux(node.left, key)
        
        return self.getAux(node.right, key)

    def get(self, key: int) -> int:
        return self.getAux(self.root, key)

    def getMin_aux(self, node):
        if not node:
            return -1

        while node.left is not None:
            node = node.left
        
        return node.val

    def getMin(self) -> int:
        return self.getMin_aux(self.root)

    def getMax_aux(self, node):
        if not node:
            return None

        while node.right is not None:
            node = node.right

        return node
        

    def getMax(self) -> int:
        ans=self.getMax_aux(self.root)
        if not ans:
            return -1
        else:
            return ans.val

    def removeAux(self, node, key):
        if not node:
            return None

        if node.key == key:
            if not node.left and not node.right:
                return None
            elif not node.left:
                return node.right
            elif not node.right:
                return node.left
            else:
                max_node = self.getMax_aux(node.left)
                self.removeAux(node, max_node.key)
                max_node.left = node.left
                max_node.right = node.right
                return max_node
        else:
            if key > node.key:
                node.right = self.removeAux(node.right, key)
            elif key < node.key:
                node.left = self.removeAux(node.left, key)
        return node

    def remove(self, key: int) -> None:
        self.root = self.removeAux(self.root, key)
    
    def getInorderKeysAux(self, node, cur):
        if not node:
            return cur

        self.getInorderKeysAux(node.left, cur)
        cur.append(node.key)
        self.getInorderKeysAux(node.right, cur)

        return cur

    def getInorderKeys(self) -> List[int]:
        return self.getInorderKeysAux(self.root, [])

