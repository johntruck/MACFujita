# Design Hash Table
class HashTable:
    
    def __init__(self, capacity: int):
        self.capacity=[capacity]
        self.arr=[[] for i in range(capacity)]
        self.size=0

    def insert(self, key: int, value: int) -> None:
        loc=self.find(key)
        if loc!=-1:
            self.arr[loc[0]][loc[1]][1]=value
        else:
            self.size+=1
            if self.size>=self.capacity[-1]/2:
                self.resize()
            hash_key=key%self.capacity[-1]
            self.arr[hash_key].append([key,value])
            
    def find(self, key: int) -> int:
        for cap in reversed(self.capacity):
            hash_key=key%cap
            for i,item in enumerate(self.arr[hash_key]):
                if item[0]==key:
                    return (hash_key, i)
        return -1

    def get(self, key: int) -> int:
        loc=self.find(key)
        if loc==-1:
            return -1
        return self.arr[loc[0]][loc[1]][1]

    def remove(self, key: int) -> bool:
        loc=self.find(key)
        if loc==-1:
            return False
        self.arr[loc[0]][loc[1]]=[None,None]
        self.size-=1
        return True    

    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return self.capacity[-1]

    def resize(self) -> None:
        for _ in range(self.capacity[-1]):
            self.arr.append([])
        self.capacity.append(self.capacity[-1]*2)

        
