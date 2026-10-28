# Min Stack
class MinStack:

    def __init__(self):
        self.arr=[]
        self.mins=[]
        self.minimo=2147483647

    def push(self, val: int) -> None:
        self.arr.append(val)
        if val <= self.minimo:
            self.mins.append(val)
            self.minimo=val

    def pop(self) -> None:
        if self.arr.pop() == self.minimo:
            self.mins.pop()
            if len(self.mins)==0:
                self.minimo=2147483647
            else:
                self.minimo=self.mins[-1]

    def top(self) -> int:
        return self.arr[-1]

    def getMin(self) -> int:
        return self.minimo
        
