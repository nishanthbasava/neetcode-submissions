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
            _, i, lst = heapq.heappop(heap)
            cur.next = lst
            cur = cur.next

            if lst.next:
                heapq.heappush(heap, (lst.next.val, i, lst.next))
            
        return output.next