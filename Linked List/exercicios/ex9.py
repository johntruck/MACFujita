# LRU Cache
class LRUCache:
    class Lst:
        class N:
            def __init__(self,k):
                self.p=None
                self.n=None
                self.k=k

        def __init__(self):
            self.nds={}
            self.fn=None
            self.ln=None

        def add(self,k):
            n=self.N(k)
            n.p=self.ln
            if self.ln is not None:
                self.ln.n=n
            self.ln=n
            if len(self.nds)==0:
                self.fn=n
            self.nds[k]=n

        def rmv(self):
            n=self.fn
            if(len(self.nds)==1):
                self.fn=None
                self.ln=None
            if n.n is not None:
                n.n.p = None
                self.fn = n.n
            self.nds.pop(n.k)
            return n.k
            

        def upt(self,k):
            n=self.nds[k]
            if n.p is not None:
                n.p.n = n.n
            else:
                self.fn=n.n
            if n.n is not None:
                n.n.p = n.p
            else:
                self.ln=n.p

            self.nds.pop(k)
            self.add(k)

    def __init__(self, capacity: int):
        self.c=capacity
        self.d={}
        self.L= self.Lst()

    def get(self, key: int) -> int:
        if key in self.d:
            self.L.upt(key)
            return self.d[key]
        return -1

    def put(self, key: int, value: int) -> None:
        if key not in self.d:
            if len(self.d)==self.c:
                self.d.pop(self.L.rmv())
            self.d[key]=value
            self.L.add(key)
        else:
            self.d[key]=value
            self.L.upt(key)
        