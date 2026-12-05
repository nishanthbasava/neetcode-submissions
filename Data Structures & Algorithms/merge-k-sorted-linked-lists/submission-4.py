class ListNode:
    def __init__(self, val=None):
        self.next = None
        self.val = val

import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []

        for i, lst in enumerate(lists):
            if lst != None:
                heap.append((lst.val, i, lst))

        heapq.heapify(heap)

        output = ListNode()
        cur = output
        while heap:
            val, i, lst = heapq.heappop(heap)
            cur.next = ListNode(val)
            cur = cur.next

            if lst.next != None:
                lst = lst.next
                heapq.heappush(heap, (lst.val, i, lst))
            
        return output.next