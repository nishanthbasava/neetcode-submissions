from collections import OrderedDict, defaultdict

class LFUCache:

    # really practice how we got to this design again

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.h1 = defaultdict(OrderedDict)  # freq -> OrderedDict{key: value}, oldest first
        self.h2 = {}                        # key -> freq
        self.min_freq = 0

    def get(self, key:int) -> int:
        if key in self.h2:
            uses = self.h2[key]
            self.h2[key] += 1
            val = self.h1[uses].pop(key)
            self.h1[uses + 1][key] = val

            if uses == self.min_freq and not self.h1[uses]:
                self.min_freq += 1
            return val
    
        return -1 

    def put(self, key:int, value:int) -> None:
        if key in self.h2:
            uses = self.h2[key]
            del self.h1[uses][key]
            self.h1[uses + 1][key] = value # automatically adds it to the end of the OrderedDict
            self.h2[key] += 1
            if uses == self.min_freq and not self.h1[uses]:
                self.min_freq += 1

        else: # need to add new key to the cache
            if len(self.h2) == self.capacity:
                # first need to evict the least frequently used key
                k, _ = self.h1[self.min_freq].popitem(last=False)
                del self.h2[k]

            self.h2[key] = 1
            self.h1[1][key] = value
            self.min_freq = 1

# API Testing
lfucache = LFUCache(2)
assert lfucache.get(1) == -1, "(1) getting from an invalid key returns -1"
lfucache.put(1,2)
assert lfucache.get(1) == 2, "(2) getting from key = 1 returns 2 after being added"
lfucache.put(2,3)
assert lfucache.get(2) == 3, "(3) getting from key = 2 returns 3 after being added"
lfucache.get(2)
lfucache.put(3,4)
assert lfucache.get(1) == -1, "(4) correctly evicted key = 1 since it is the least frequently used"
assert lfucache.get(3) == 4, "(5) added new item (key = 3) after evicting key = 1"
assert lfucache.get(2) == 3, "(6) key = 2 remains after evicting key = 1"
lfucache.put(3,5)
assert lfucache.get(3) == 5, "(7) updating key = 3 results in an updated value of 5"
lfucache.get(3)
lfucache.put(4,5)
assert lfucache.get(2) == -1, "(8) key = 2 gets evicted because it is the least frequently used"
