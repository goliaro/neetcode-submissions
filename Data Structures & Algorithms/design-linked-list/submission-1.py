class ListNode:
    def __init__(self, val=0):
        self.val=val
        self.next=None
        self.prev=None

class MyLinkedList:

    def __init__(self):
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head 
        self.size = 0

    def get(self, index: int) -> int:
        # if index < 0 or index >= self.size:
        #     return -1
        # if index <= self.size // 2:
        #     cur = self.head
        #     for i in range(index):
        #         cur = cur.next
        #     assert cur and cur != self.head and cur != self.tail
        #     return cur.val
        # else:
        #     cur = self.tail
        #     for i in range(index):
        #         cur = cur.prev
        #     assert cur and cur != self.head and cur != self.tail
        #     return cur.val
        if index < 0 or index >= self.size:
            return -1
        # if index <= self.size // 2:
        cur = self.head
        for i in range(index+1):
            cur = cur.next
        # else:
        #     cur = self.tail
        #     for i in range(index+1):
        #         cur = cur.prev
        
        assert cur and cur != self.head and cur != self.tail
        return cur.val

    def addAtHead(self, val: int) -> None:
        old_next = self.head.next
        new_node = ListNode(val)
        self.size +=1
        # update head, old_next, size
        self.head.next = new_node
        new_node.prev = self.head
        old_next.prev = new_node
        new_node.next = old_next

    def addAtTail(self, val: int) -> None:
        old_prev = self.tail.prev
        new_node = ListNode(val)
        self.size += 1

        # update size, old_prev, tail
        old_prev.next = new_node
        new_node.prev = old_prev
        self.tail.prev = new_node
        new_node.next = self.tail
        

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return
        elif index == self.size:
            return self.addAtTail(val)
        else:
            # get ptr to obj before. 0 -> prev=head
            prev = self.head
            for i in range(index):
                prev = prev.next
            nxt = prev.next
            new_node = ListNode(val)
            # update size, prev, nxt
            self.size += 1
            prev.next = new_node
            new_node.prev = prev
            nxt.prev = new_node
            new_node.next = nxt

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
        prev = self.head
        for i in range(index):
            prev = prev.next
        node = prev.next
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev
        self.size -=1
        del node


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)