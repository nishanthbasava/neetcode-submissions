class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # O(n) time
        # O(n) space

        # frequency table
        # max-heap
        # return top k

        # bucket sort based on frequencies is the O(n), O(n) solution. pretty interesting...

        buckets = [[] for _ in range(len(nums))] # 1-indexed by frequency
        hashset = {}

        for num in nums:
            hashset[num] = hashset.get(num, 0) + 1

        for num in hashset:
            buckets[hashset[num] - 1].append(num)

        output = []
        cur = len(buckets) - 1
        while len(output) != k:
            if buckets[cur] == []:
                cur -= 1
            else:
                output.append(buckets[cur][-1])
                buckets[cur].pop()

        return output

        

'''
        import heapq

        counts = Counter(nums)
        heap = []
        for num in counts:
            heapq.heappush(heap, (-counts[num], num))

        output = []
        for i in range(k):
            output.append(heapq.heappop(heap)[1])

        return output



'''

'''
Design version: streaming top-k

Design a class that tracks element frequencies in a stream and answers top-k queries at any time.

python
class FrequencyTracker:
    def __init__(self): ...
    def add(self, num: int) -> None:       # record one occurrence
    def remove(self, num: int) -> None:    # undo one occurrence (no-op if absent)
    def top_k(self, k: int) -> List[int]:  # k most frequent, any order among ties

'''