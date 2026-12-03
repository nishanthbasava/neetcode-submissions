from bisect import bisect_left, bisect_right

class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:

        lo = 0
        hi = len(nums)

        while lo < hi:
            mid = (lo + hi) // 2

            if nums[mid] >= target:
                hi = mid
            else:
                lo = mid + 1

        if lo <= len(nums) -1 and nums[lo] == target:
            i = lo
            j = lo
            while j <= len(nums) - 1 and nums[j] == target:
                j += 1
            return [i, j-1]

        return [-1, -1]



        '''
        i = bisect_left(nums, target)
        j = bisect_right(nums, target) - 1

        if i < len(nums) and nums[i] == target:
            return [i, j]

        return [-1,-1]
        '''