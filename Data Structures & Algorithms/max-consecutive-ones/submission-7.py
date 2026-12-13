class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        longest_seq = 0
        temp = 0
        for num in nums:
            if num == 1:
                temp += 1
            else:
                temp = 0
            longest_seq = max(longest_seq, temp)
        return longest_seq