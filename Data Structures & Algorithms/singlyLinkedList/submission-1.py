class LinkedList:
    
    def __init__(self):
        self.lList = list()
    
    def get(self, index: int) -> int:
        if index >= len(self.lList):
            return -1
        return self.lList[index]

    def insertHead(self, val: int) -> None:
        self.lList.insert(0, val)
        

    def insertTail(self, val: int) -> None:
        self.lList.append(val)
        

    def remove(self, index: int) -> bool:
        if (index >= len(self.lList)):
            return False
        self.lList.pop(index)
        return True
        

    def getValues(self) -> List[int]:
        return self.lList
        
