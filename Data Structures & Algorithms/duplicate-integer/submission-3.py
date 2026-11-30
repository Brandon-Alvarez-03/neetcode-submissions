class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counter = {}
        for num in nums:
            if num in counter:
                return True
            else:
                counter[num] = 1
        # for v in counter.values():
        #     if v > 1:
        #         return True
        return False