class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # we want to check that the target minus current exists in a dict
        # if exists in dict return that idx and curr idx because their vals sum to targ
        pairs = {nums[0]: 0}
        for i in range(1, len(nums)):
            check = target - nums[i]
            if check in pairs:
                return [pairs[check], i]
            else:
                pairs[nums[i]] = i
        return []
