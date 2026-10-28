# Reverse Linked List
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        vals=[]
        while head is not None:
            vals.append(head)
            head=head.next
        vals=list(reversed(vals))
        for i,n in enumerate(vals):
            if i == len(vals)-1:
                n.next=None
            else:
                n.next=vals[i+1]
        if len(vals)>0:
            return vals[0]
        else:
            return head
