from bisect import bisect_right
from collections import defaultdict

class TimeMap:
    def __init__(self):
        self.hashmap = defaultdict(list)

    # O(1) amortized
    def set(self, key:str, value:str, timestamp:int) -> None:
        self.hashmap[key].append((timestamp, value))

    # O(logn)
    def get(self, key:str, timestamp:int) -> str:
        if key in self.hashmap:
            arr = self.hashmap[key]
            i = bisect_right(arr, timestamp, key = lambda v:v[0]) - 1
            if i >= 0:
                return arr[i][1]
        return ""

# API Testing
timemap = TimeMap()
assert timemap.get("hello", 3) == "", "(1), invalid key"
timemap.set("hello", "value", 3)
assert timemap.get("hello", 3) == "value", "(2), valid key that was just added"
assert timemap.get("hello", 2) == "", "(3), invalid timestamp before last valid timestamp"