# Copy Linked List with Random Pointer
"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        d={}
        nds=[]
        while head is not None:
            cpy=Node(head.val)
            nds.append((cpy, head))
            d[head]=cpy
            head=head.next
        for i,(n1,n2) in enumerate(nds):
            if n2.next is not None:
                n1.next=d[n2.next]
            if n2.random is not None:
                n1.random=d[n2.random]
        if len(nds)>0:
            return nds[0][0]