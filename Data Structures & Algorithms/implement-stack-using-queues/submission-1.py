from collections import deque


class MyStack:

    def __init__(self):
        self._deque = deque()
        self._size = 0

    def push(self, x: int) -> None:
        self._deque.appendleft(x)
        self._size += 1

    def pop(self) -> int:
        if self._size == 0:
            return -1
        self._size -= 1
        return self._deque.popleft()

    def top(self) -> int:
        return self._deque[0]
        

    def empty(self) -> bool:
        return self._size == 0


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()