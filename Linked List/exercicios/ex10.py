# Merge K Sorted Linked Lists
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from heapq import *
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        root=ListNode()
        head=root
        h=[]
        for i,l in enumerate(lists):
            if l is not None:
                heappush(h,(l.val, i, l))
        while len(h)>0:
            mini=heappop(h)
            if mini[2].next is not None:
                heappush(h,(mini[2].next.val, mini[1],mini[2].next))
            head.next=mini[2]
            head=head.next
        return root.next


            