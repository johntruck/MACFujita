# Add Two Numbers
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        a=[]
        b=[]
        while l1 is not None:
            a.append(str(l1.val))
            l1=l1.next
        while l2 is not None:
            b.append(str(l2.val))
            l2=l2.next
        
        a=list(reversed(a))
        b=list(reversed(b))

        a=int(''.join(a))
        b=int(''.join(b))

        ans=a+b
        ans=list(str(ans))
        last=None
        root=None
        for i,c in enumerate(list(reversed(ans))):
            n=ListNode(val=int(c))
            if i==0:
                root=n
            if last is not None:
                last.next=n
            last=n
        return root
