class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # O(n) time
        # O(n) space

        # frequency table
        # max-heap
        # return top k

        import heapq

        counts = Counter(nums)
        heap = []
        for num in counts:
            heapq.heappush(heap, (-counts[num], num))

        output = []
        for i in range(k):
            output.append(heapq.heappop(heap)[1])

        return output