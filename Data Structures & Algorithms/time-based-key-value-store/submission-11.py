class TimeMap:
    def __init__(self):#, key=None, value=None, timestamp=None):
        self.key = {}
        self.value = []#[value]
        self.timestamp = []#[timestamp]
        self.count = 0

    def set(self, key: str, value: str, timestamp: int) -> None:
        #if self.key[0] is not None:
        if key not in self.key:
            self.key[key] = self.count
            self.value.append([])
            self.timestamp.append([])
            self.count += 1
        
        self.value[self.key[key]].append(value)

        
        self.timestamp[self.key[key]].append(timestamp)
        
        #self.timestamp.append(timestamp)
        #else:
        #self.key[0] = key
        #self.value[0].append(value)
        #self.timestamp[0] = timestamp

    def get(self, key: str, timestamp: int) -> str:
        if key in self.key:
            i = self.key[key]
        else:
            return ""
        #print(self.key, i)
        #print(self.timestamp[i])
        #return ""

        st = self.timestamp[i]
        sv = self.value[i]

        l = 0
        r = len(st) - 1
        
        ret = ""
        
        while l <= r:
            mid = (l + r) // 2
            if st[mid] <= timestamp:
                ret = sv[mid]
                l = mid + 1
            else:
                r = mid - 1
        
        return ret
        