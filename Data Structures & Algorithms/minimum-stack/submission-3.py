class MinStack:

    def __init__(self):
        self._stack = []
        self._size = 0

    def push(self, val: int) -> None:
        curr_min = val if not self._stack else min(val, self._stack[-1][1])
        self._stack.append((val, curr_min))

    def pop(self) -> None:
        self._stack.pop()

    def top(self) -> int:
        return self._stack[-1][0]
        

    def getMin(self) -> int:
        return self._stack[-1][1]
