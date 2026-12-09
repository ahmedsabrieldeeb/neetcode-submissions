class Stack:
    def __init__(self):
        self._stack = []
        self._size = 0
    
    def is_empty(self) -> bool:
        return self._size == 0
    
    def push(self, value: int) -> None:
        self._stack.append(value)
        self._size += 1
    
    def pop(self) -> int:
        if self.is_empty():
            raise IndexError("pop from empty stack")
        
        self._size -= 1
        return self._stack.pop()
    
    def peak(self) -> int:
        if self.is_empty():
            raise IndexError("peak from empty stack")
        
        return self._stack[-1]
    
    def free_stack(self) -> None:
        self._stack = []
        self._size = 0


class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = Stack()

        for op in operations:
            if op == '+':
                temp_score = stack.pop()
                new_score = temp_score + stack.peak()
                stack.push(temp_score)
                stack.push(new_score)

            elif op == 'D':
                stack.push(stack.peak() * 2)

            elif op == 'C':
                stack.pop()

            else:
                stack.push(int(op))  # handles negatives too

        final_score = 0
        while not stack.is_empty():
            final_score += stack.pop()

        return final_score