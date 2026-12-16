class Listnode:
    def __init__(self,val=0,next=None):
       self.val=val
       self.next=next
    def reverselist(head):
       if head is None or head.next is None:
        return head
    newHead=reverselist(head.next)
    head.next.next=head
    head.next=None
        return newhead
    head=Listnode(1)
    head.next=Listnode(2)
    head.next.next=Listnode(3)
    head.next.next.next=Listnode(4)
    head.next.next.next.next=Listnode(5)
head=reverselist(head)
temp=head
while temp:
    print(temp.val,end="->")
    temp=temp.next
print("None")               