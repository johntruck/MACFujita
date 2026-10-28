# Remove Nth Node From End of List
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        root=head
        arr=[]
        while head is not None:
            arr.append(head)
            head=head.next
        if n==len(arr):
            return root.next
        else:
            arr[len(arr)-n-1].next=arr[len(arr)-n].next
            return root