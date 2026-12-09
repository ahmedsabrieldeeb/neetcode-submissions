class MinStack:

    def __init__(self):
        self._stack = []
        self._sorted = []
        self._size = 0

    def push(self, val: int) -> None:
        self._stack.append(val)
        self._sorted.append(val)
        self._sorted = sorted(self._sorted)
        self._size += 1


    def pop(self) -> None:
        if self._size == 0:
            raise IndexError("pop from empty list")
        
        popped = self.top()
        self._stack.pop()
        self._size -= 1
        self._sorted.remove(popped)
        self._sorted  = sorted(self._sorted)



    def top(self) -> int:
        if self._size == 0:
            raise IndexError("top from empty list")
        
        return self._stack[-1]

    def getMin(self) -> int:
        if self._size == 0:
            raise IndexError("getMin from empty list")
        
        return self._sorted[0]

        
