from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.values = dict() # key, Timestamp, -> value
        self.keys = defaultdict(list) # key -> timestamps

    def set(self, key: str, value: str, timestamp: int) -> None:
        t = (key, timestamp)
        self.values[t] = value
        self.keys[key].append(timestamp)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.keys:
            return ""
        t = (key, timestamp)
        if t in self.values:
            return self.values[t]
        
        last = ""
        key_timestamps = self.keys[key]
        for t in key_timestamps:
            if t > timestamp:
                break
            last = self.values[(key,t)]
        return last