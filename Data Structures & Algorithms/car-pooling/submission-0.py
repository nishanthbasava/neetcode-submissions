from typing import List


class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        events = []
        for passengers, start, end in trips:
            events.append((start, passengers))     # pick up
            events.append((end, -passengers))      # drop off

        events.sort()                              # at a tie, drop-offs (negative) come first

        load = 0
        for _, change in events:
            load += change
            if load > capacity:
                return False
        return True