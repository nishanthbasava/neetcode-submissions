class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        # O(nlogn) time
        # O(n) space

        # Initial thought is to sort them to find the overlapping intervals, then when you encounter two that are merged, just pop the top and push on the merged interval

        # I think a stack would work for this problem. 
        intervals.sort(key=lambda v:v[0])
        stk = []

        for interval in intervals:
            new = interval
            if stk and stk[-1][1] >= interval[0]:
                last = stk.pop()
                new = [min(last[0], interval[0]), max(last[1], interval[1])]
            stk.append(new)

        return stk