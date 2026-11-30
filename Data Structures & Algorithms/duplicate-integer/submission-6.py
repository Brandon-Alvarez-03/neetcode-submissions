class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # use hash map to track character and its freq
        tracker = {}
        # for loop, if already exists return true, else increment
        for num in nums:
            if num in tracker:
                return True
            else:
                tracker[num] = 1
        return False