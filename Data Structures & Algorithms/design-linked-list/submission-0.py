class ListNode:
    def __init__(self, val):
        self._val = val
        self._next = None
    

class MyLinkedList:

    def __init__(self):
        self._head = None
        self._size = 0
        self._tail = None
        

    def get(self, index: int) -> int:
        if index < 0 or index >= self._size:
            return -1

        current_node = self._head
        for i in range(index):
            current_node = current_node._next
        
        return current_node._val
        

    def addAtHead(self, val: int) -> None:
        new_node = ListNode(val)
        
        new_node._next = self._head
        self._head = new_node
        
        if self._size == 0:
            self._tail = new_node
        
        self._size += 1

    def addAtTail(self, val: int) -> None:
        new_node = ListNode(val)
        
        if self._size == 0:
            self._head = new_node
            self._tail = new_node
        else:
            self._tail._next = new_node
            self._tail = new_node

        self._size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self._size:
            return

        if index == 0:
            self.addAtHead(val)
            return

        if index == self._size:
            self.addAtTail(val)
            return

        new_node = ListNode(val)
        current_node = self._head
        for _ in range(index - 1):
            current_node = current_node._next

        new_node._next = current_node._next
        current_node._next = new_node

        self._size += 1

    def deleteAtIndex(self, index: int) -> None:
        if self._size == 0 or index < 0 or index >= self._size:
            return

        if index == 0:
            self._head = self._head._next
            if self._size == 1:
                self._tail = None
        else:
            current_node = self._head
            for i in range(index - 1):
                current_node = current_node._next
            
            current_node._next = current_node._next._next
            if index == self._size - 1:
                self._tail = current_node

        self._size -= 1
        return


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)