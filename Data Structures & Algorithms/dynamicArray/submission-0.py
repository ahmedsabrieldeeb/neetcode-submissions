class DynamicArray:
    
    def __init__(self, capacity: int):
        self.__items = [None] * capacity
        self.__size = 0
        self.__capacity = capacity

    def get(self, i: int) -> int:
        return self.__items[i]

    def set(self, i: int, n: int) -> None:
        self.__items[i] = n


    def pushback(self, n: int) -> None:
        if self.__size == self.__capacity:
            self.resize()

        self.__items[self.__size] = n
        self.__size += 1

    def popback(self) -> int:
        if self.__size == 0:
            return

        last_element = self.__items[self.__size - 1]
        self.__items[self.__size - 1] = None
        self.__size -= 1
        return last_element

    def resize(self) -> None:
        self.__items = self.__items + [None] * self.__capacity
        self.__capacity = self.__capacity * 2

    def getSize(self) -> int:
        return self.__size

    def getCapacity(self) -> int:
        return self.__capacity
