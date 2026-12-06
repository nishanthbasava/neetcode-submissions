from bisect import bisect_right

class TimeMap:

    def __init__(self):
        self.hashmap = defaultdict(list)

    def set(self, key:str, value:str, timestamp:int) -> None:
        self.hashmap[key].append((timestamp, value))

    def get(self, key:str, timestamp:int) -> str:
        if key in self.hashmap:
            arr = self.hashmap[key]
            i = bisect_right(arr, timestamp, key=lambda v:v[0]) - 1
            if i >= 0:
                return arr[i][1]
        return ""

# API Testing
timemap = TimeMap()
assert timemap.get("hello", 3) == "", "(1), initial empty timemap get"
timemap.set("hello", "world", 3)
assert timemap.get("hello", 3) == "world", "(2), get call after setting hello => (3, world)"
assert timemap.get("hello", 2) == "", "(3), get call before all valid timestamps for key='hello'"
timemap.set("testing", "123", 5) 
assert timemap.get("test", 4) == "", "(4), get from an invalid key"
assert timemap.get("testing", 7) == "123", "(5), get from key=testing with timestamp below timestamp argument"
timemap.set("testing", "456", 7)
assert timemap.get("testing", 7) == "456", "(6), get from key=testing with timestamp below timestamp argument after adding value=456 for ts=7"