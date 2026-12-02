# 14:11
import heapq

class MedianFinder:
    # O(n) space

    def __init__(self):
        self.max_heap = [] # 1.. x
        self.min_heap = [] # x + 1..

    # O(logn)
    def addNum(self, num:int) -> None:
        if self.max_heap and num > -self.max_heap[0]:
            heapq.heappush(self.min_heap, num)
        
        else: # so even if both are empty, push onto max_heap
            heapq.heappush(self.max_heap, -num)

        # Fix the imbalance, if there is one
        if len(self.max_heap) == len(self.min_heap) + 2:
            heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))

        if len(self.min_heap) >= len(self.max_heap) + 2:
            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))

    # O(1)
    def findMedian(self) -> double:
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        elif len(self.min_heap) > len(self.max_heap):
            return self.min_heap[0]
        else:
            return (self.min_heap[0] - self.max_heap[0]) / 2.0



# API Testing
finder = MedianFinder()
finder.addNum(3)
assert finder.findMedian() == 3.0, "(1) find median for single value, 3.0"
finder.addNum(5)
assert finder.findMedian() == 4.0, "(2) find median for two values, 3.0 and 5.0"
finder.addNum(7)
assert finder.findMedian() == 5.0, "(3) find median for odd number of values"


# can we call findMedian on an empty list? NO.
