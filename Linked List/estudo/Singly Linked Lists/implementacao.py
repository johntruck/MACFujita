# Design Singly Linked List
class LinkedList:
    class Node():
        def __init__(self,val=0,next=None):
            self.val=val
            self.next=next
    
    def __init__(self):
        self.head=None
        self.tail=None
    
    def get(self, index: int) -> int:
        idx=0
        head=self.head
        while head is not None:
            if idx==index:
                return head.val
            idx+=1
            head=head.next
        return -1

    def insertHead(self, val: int) -> None:
        n=self.Node(val=val)
        if self.head is None:
            self.tail=n
        n.next=self.head
        self.head=n

    def insertTail(self, val: int) -> None:
        n=self.Node(val=val)
        if self.head is None:
            self.head=n
        if self.tail is not None:
            self.tail.next=n
        self.tail=n

    def remove(self, index: int) -> bool:
        idx=0
        last=None
        head=self.head
        while head is not None:
            if idx==index:
                if head == self.head:
                    self.head=head.next
                else:
                    last.next=head.next
                    if head==self.tail:
                        self.tail=last

                return True
            last=head
            idx+=1
            head=head.next
        return False

    def getValues(self) -> List[int]:
        ans=[]
        head=self.head
        while head is not None:
            ans.append(head.val)
            head=head.next
        return ans
