class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        longest_seq = 0
        temp = 0
        for num in nums:
            if num == 1:
                temp += 1
                if temp > longest_seq:
                    longest_seq = temp
            else:
                if temp > longest_seq:
                    longest_seq = temp
                temp = 0
        return longest_seq