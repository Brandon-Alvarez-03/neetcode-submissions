class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # use a hash map
        # create empty dict
        count = {}
        # iterate through list
        for num in nums:
        # check if number in dict
           if num in count:
        # if in dict, early return true for containing dupe
               return True
        # else add to dict with count of 1
           else:
               count[num] = 1
        return False