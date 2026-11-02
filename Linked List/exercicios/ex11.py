# Reverse Nodes in K-Group
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        root=head
        def reverseGroup(last, ndes):
            tmp=ndes[-1].next
            for node in reversed(ndes):
                if last is not None:
                    last.next=node
                last=node
            last.next=tmp
            return last
        ctr=0
        last = None
        nds=[]
        first_group=True
        while head is not None:
            ctr+=1
            nds.append(head)
            if ctr==k:
                if first_group:
                    root=head
                    first_group=False
                last = reverseGroup(last, nds)
                nds=[]
                ctr=0
                head = last.next
            else:
                head=head.next
        return root
