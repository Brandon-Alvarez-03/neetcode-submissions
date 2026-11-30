class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # check and the difference
        # use a dictionary to track the number and its index
        tracker = {}
        # iterate through nums using i to track indexes
        for i in range(len(nums)):
            # track the number that would add to the curr number to get target
            check = target - nums[i]
            if check in tracker:
                # if it's in the dict with its val being idx, simply return its idx with curr num idx
                return [tracker[check], i]
            else:
                # otherwise add it to the tracker with the idx
                tracker[nums[i]] = i
        # if no two numbers sum tot he target, return no indices
        return []