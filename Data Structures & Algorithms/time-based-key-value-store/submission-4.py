#3:22

'''
1. Clarify Question + Edge Cases
2. Write Tests Before
3. Brute Force vs Proposed w/ Complexity
    Insight on input -> data structure
4. Narrate while coding/tests
5. Finish by restating final time/space complexity
'''

'''
Loop invariant, it's something that stays true every time through the loop, and it's what makes the loop correct.

"Everything left of my low pointer has a timestamp at or below the target, and everything right of my high pointer is above it." So when the loop ends, the answer is just the entry just left of low.
'''
from bisect import bisect_right

class TimeMap:

    def __init__(self):
        self.map = {} # key => [(timestamp, value)]

    def set(self, key:str, value:str, timestamp:int) -> None:
        if key in self.map:
            self.map[key].append((timestamp, value))

        else:
            self.map[key] = [(timestamp, value)]

    def get(self, key:str, timestamp:int) -> int:
        if key in self.map:
            arr = self.map[key]

            i = bisect_right(arr, timestamp, key=lambda v:v[0]) - 1

            if i >= 0 and arr[i][0] <= timestamp:
                return arr[i][1]
            else:
                return ""

        else:
            return ""

# Why Hashmap? We want random lookup, and a hashmap gives us O(1) lookup and O(1) for adding to it.
# Why array? We want an ordering since it might not be a direct match and we want to search for the greatest valid key. Since values come in sorted, we can just append to the end in O(1), and binary search when getting.



# API testing
timeMap = TimeMap()
timeMap.set("foo", "newer", 2)
timeMap.set("foo", "older", 3)
timeMap.set("bar", "unique", 2)

assert timeMap.get("foo", 3) == "older", "exact match at timestamp 3 failed"
assert timeMap.get("foo", 2) == "newer", "exact match at timestamp 2 failed"
assert timeMap.get("foo", 10) == "older", "lookup after last timestamp failed"
assert timeMap.get("foo", 1) == "", "lookup before first timestamp failed"
assert timeMap.get("bar", 1) == "", "lookup before first timestamp for bar failed"
assert timeMap.get("baz", 5) == "", "unknown key lookup failed"
print("all tests passed")