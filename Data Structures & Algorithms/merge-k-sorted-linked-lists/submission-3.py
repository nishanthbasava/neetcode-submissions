import heapq

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # O(k + nlogk)
        # O(k) auxiliary space

        output = ListNode()
        heap = []

        for i, lst in enumerate(lists):
            if lst != None:
                heapq.heappush(heap, (lst.val, i, lst))

        cur = output
        while heap:
            val, i, node = heapq.heappop(heap)
            cur.next = ListNode(val)
            cur = cur.next

            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))

        return output.next