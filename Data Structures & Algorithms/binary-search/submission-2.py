class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # step one define left and right bounds
        l, r = 0, len(nums) - 1
        # set while loop that will check for whether l is <= r
        while l <= r:
            # determine the midpoint with an average (if odd we will take left val bu floor div)
            m = (l + r) // 2
            #check if target is on right which would make mid + 1 new left
            if target > nums[m]:
                l = m + 1 
            # check if target is on left which would make mid - 1 new right
            elif target < nums[m]:
                r = m - 1
            # else this must mean they are equal so return the idx
            else:
                return m
        return -1