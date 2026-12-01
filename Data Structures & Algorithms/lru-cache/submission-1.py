# Get, want O(1), so likely want to use a hashmap of some sort

# Put, want O(1). Need way to handle exceeding capacity (accessing oldest). For this sequential ordering, use doubly linked list.

class Node:
    def __init__(self, key=None, val=None):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity:int):
        self.capacity = capacity
        self.hashmap = {}
        self.head = Node() # dummy head
        self.tail = Node() # dummy tail
        self.head.next = self.tail
        self.tail.prev = self.head

    # O(1)
    def _move_to_end(self, node:Node):
        self.tail.prev.next = node
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev = node

    # O(1)
    def _remove_node(self, node:Node):
        node.prev.next = node.next
        node.next.prev = node.prev

    # O(1)
    def get(self, key:int) -> int:
        if key in self.hashmap:
            node = self.hashmap[key]
            self._remove_node(node)
            self._move_to_end(node)
            return node.val
        else:
            return -1
            
    # O(1)
    def put(self, key:int, value:int) -> None:
        if key in self.hashmap:
            node = self.hashmap[key]
            self._remove_node(node)
            node.val = value

        else:
            if len(self.hashmap) == self.capacity:
                del self.hashmap[self.head.next.key]
                self.head.next = self.head.next.next
                self.head.next.prev = self.head
            
            node = Node(key, value)
            self.hashmap[key] = node
                
        self._move_to_end(node)
                

# API Testing
cache = LRUCache(2)
cache.put(3,5)
cache.put(4,6)
assert cache.get(3) == 5, "getting from cache with valid index 3"
assert cache.get(5) == -1, "getting from cache with invalid index 5"
cache.put(5,3)
assert cache.get(4) == -1, "getting from cache with removed index of 4"
assert cache.get(5) == 3, "getting from cache with new, valid index 5"

