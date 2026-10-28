# Reorder Linked List
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        arr=[]
        while head is not None:
            arr.append(head)
            head=head.next
        idx1=0
        idx2=len(arr)-1
        ans=[]
        for i in range(len(arr)):
            if i%2==0:
                ans.append(arr[idx1])
                idx1+=1
            else:
                ans.append(arr[idx2])
                idx2-=1

        for i, n in enumerate(ans):
            if i < len(ans)-1:
                n.next=ans[i+1]
            else:
                n.next=None