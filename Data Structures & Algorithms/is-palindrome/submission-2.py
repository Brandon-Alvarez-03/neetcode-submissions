class Solution:
    def isPalindrome(self, s: str) -> bool:
        # the goal is to use two pointers
        # start from either end with i and j and compare until i > j
        i, j = 0, len(s) - 1
        while i < j:
            if not s[i].isalnum():
                i += 1
                continue
            if not s[j].isalnum():
                j -= 1
                continue

            if s[i].lower() != s[j].lower():
                return False
            
            i += 1
            j -= 1
        return True