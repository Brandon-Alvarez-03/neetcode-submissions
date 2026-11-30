class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # hash map again
        # add first postion to hashmap with it's index as the val
        # iterate through and check target minus curr
        # if in dict return indexes of hash pair and curr
        # else move on to the next index and repeat
        # if end without then there mustn't be a solution
        pairs = {nums[0]: 0}
        for i in range(1, len(nums)):
            check = target - nums[i]
            if check in pairs:
                return [pairs[check], i]
            else:
                pairs[nums[i]] = i