from typing import List

class ListNode:
    def __init__(self, val):
        self._val = val
        self._next = None

class LinkedList:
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

    def insertHead(self, val: int) -> None:
        new_node = ListNode(val)
        
        new_node._next = self._head
        self._head = new_node
        
        if self._size == 0:
            self._tail = new_node
        
        self._size += 1

    def insertTail(self, val: int) -> None:
        new_node = ListNode(val)
        
        if self._size == 0:
            self._head = new_node
            self._tail = new_node
        else:
            self._tail._next = new_node
            self._tail = new_node

        self._size += 1

    def remove(self, index: int) -> bool:
        if self._size == 0 or index < 0 or index >= self._size:
            return False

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
        return True

    def getValues(self) -> List[int]:
        linked_list = []

        if self._size == 0:
            return linked_list

        current_node = self._head
        for i in range(self._size):
            linked_list.append(current_node._val)
            current_node = current_node._next
        
        return linked_list


class Deque:
    
    def __init__(self):
        self._queue = LinkedList()

    def isEmpty(self) -> bool:
        if self._queue._size == 0:
            return True
        else:
            return False

    def append(self, value: int) -> None:
        self._queue.insertTail(value)

    def appendleft(self, value: int) -> None:
        self._queue.insertHead(value)

    def pop(self) -> int:
        if self._queue._size == 0:
            return -1
        value = self._queue.get(self._queue._size-1)
        self._queue.remove(self._queue._size-1)
        return value

    def popleft(self) -> int:
        if self._queue._size == 0:
            return -1
        value = self._queue.get(0)
        self._queue.remove(0)
        return value
