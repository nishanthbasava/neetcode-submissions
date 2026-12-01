from bisect import bisect_right

class TimeMap:
    def __init__(self):
        # I'll use a hashmap for O(1) lookup
        # Then lists for binary search for O(logn) lookup, since the keys are inserted in sequential order
        self.hashmap = {}

    def set(self, key:str, value:str, timestamp:int) -> None:
        if key in self.hashmap:
            self.hashmap[key].append((timestamp, value))
        else:
            self.hashmap[key] = [(timestamp, value)]

    def get(self, key:str, timestamp:int) -> str:
        if key in self.hashmap:
            arr = self.hashmap[key]
            i = bisect_right(arr, timestamp, key=lambda v:v[0]) - 1
            if i > -1:
                return arr[i][1]
            
        return ""


# API Testing
timeMap = TimeMap()
timeMap.set("foo", "earlier", 3)
timeMap.set("foo", "later", 5)
timeMap.set("bar", "hello", 9)
assert timeMap.get("foo", 3) == "earlier", "(1) foo earlier get call"
assert timeMap.get("foo", 5) == "later", "(2) foo later get call"
assert timeMap.get("bar", 3) == "", "(3) unknown key foo get call"
assert timeMap.get("bar", 8) == "", "(4) key before first entry in bar get call"
assert timeMap.get("bar", 10) == "hello", "(5) valid get call to bar"