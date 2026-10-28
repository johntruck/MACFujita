# Linked List Cycle Detection
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        vstd=set()
        while head is not None:
            if head in vstd:
                return True
            else:
                vstd.add(head)
            head=head.next
        return False