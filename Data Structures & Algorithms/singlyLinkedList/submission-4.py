class LinkedList:
    
    def __init__(self):
        self.__list = []
        self.__size = 0
    
    def get(self, index: int) -> int:
        if index < 0 or index >= self.__size:
            return -1
        
        return self.__list[index]

    def insertHead(self, val: int) -> None:
        self.__list.insert(0, val)
        self.__size += 1

    def insertTail(self, val: int) -> None:
        self.__list.append(val)
        self.__size += 1

    def remove(self, index: int) -> bool:
        if index < 0 or index >= self.__size:
            return False
        
        self.__list.pop(index)
        self.__size -= 1
        return True

    def getValues(self) -> List[int]:
        return self.__list
        
