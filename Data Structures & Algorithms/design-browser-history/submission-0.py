class ListNode:
    def __init__(self, val):
        self._val = val
        self._next = None
        self._prev = None
    

class MyLinkedList:

    def __init__(self):
        self._head = None
        self._size = 0
        self._tail = None
        
        

    def addAtTail(self, val: str) -> None:
        new_node = ListNode(val)
        
        if self._size == 0:
            self._head = new_node
            self._tail = new_node
        else:
            self._tail._next = new_node
            new_node._prev = self._tail
            new_node._next = None
            self._tail._next = new_node
            self._tail = new_node

        self._size += 1
    
    def clearAfterCurrent(self, curr: ListNode) -> None:
        if curr == self._tail:
            return
        
        curr._next = None
        self._tail = curr


class BrowserHistory:

    def __init__(self, homepage: str):
        self._linkedList = MyLinkedList()
        self._linkedList.addAtTail(homepage)
        self._curr = self._linkedList._head

    def visit(self, url: str) -> None:
        self._linkedList.clearAfterCurrent(self._curr)
        self._linkedList.addAtTail(url)
        self._curr = self._linkedList._tail
        
    def back(self, steps: int) -> str:
        while self._curr != self._linkedList._head:
            self._curr = self._curr._prev
            steps -= 1
            if steps == 0:
                break
            
        return self._curr._val

    def forward(self, steps: int) -> str:
        while self._curr != self._linkedList._tail:
            self._curr = self._curr._next
            steps -= 1
            if steps == 0:
                break
        
        return self._curr._val
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)