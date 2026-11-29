from bisect import bisect_left

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i = bisect_left(nums, target)
        if i <= len(nums) - 1 and nums[i] == target:
            return i
        return -1

        #bisect_left returns the index of the first value >= to val
        #bisect_right returns the index of the first value > to val