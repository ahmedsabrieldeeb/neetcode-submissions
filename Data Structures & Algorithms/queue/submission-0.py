class Deque:
    
    def __init__(self):
        self._queue = []
        self._size = 0

    def isEmpty(self) -> bool:
        if self._size == 0:
            return True
        else:
            return False

    def append(self, value: int) -> None:
        self._queue.append(value)
        self._size += 1

    def appendleft(self, value: int) -> None:
        self._queue.insert(0, value)
        self._size += 1

    def pop(self) -> int:
        if self._size == 0:
            return -1
        value = self._queue.pop(self._size-1)
        self._size -= 1
        return value        

    def popleft(self) -> int:
        if self._size == 0:
            return -1
        value = self._queue.pop(0)
        self._size -= 1
        return value
        
