# Time Based Key-Value Store
import bisect
class TimeMap:
    def __init__(self):
        self.d={}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.d:
            self.d[key]=[]
        self.d[key].append([value,timestamp]) 

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.d:
            return ""
        arr=self.d[key]
        i = bisect.bisect_right(arr, timestamp, key=lambda x: x[1])-1
        # print(i,arr)
        if 0 <= i < len(arr) and arr[i][1]<=timestamp:
            return arr[i][0]
        else:
            return ""