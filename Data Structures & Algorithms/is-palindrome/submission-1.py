class Solution:
    def isPalindrome(self, s: str) -> bool:
        # if len(s) == 1:
        #     return True

        # def isAlphaNumeric(s):
        #     res = ''
        #     for char in s:
        #         if char.isalnum():
        #             res += char
        #         else: continue
        #     return res
        
        # stripped_string = isAlphaNumeric(s.lower())
        # i = 0
        # j = len(stripped_string) - 1
        # while i < j:
        #     if stripped_string[i] != stripped_string[j]:
        #         return False
            
        #     i += 1
        #     j -= 1
        # return True
        left, right = 0, len(s) - 1

        while left < right:
            # Move the left pointer forward if it's not pointing to an alphanumeric character
            while left < right and not s[left].isalnum():
                left += 1

            # Move the right pointer backward if it's not pointing to an alphanumeric character
            while left < right and not s[right].isalnum():
                right -= 1

            # Now both s[left] and s[right] are alphanumeric
            # Compare them in lowercase to ignore case sensitivity
            if s[left].lower() != s[right].lower():
                return False  # Characters don't match → not a palindrome

            # Move inward
            left += 1
            right -= 1

        # If the loop completes, it's a palindrome
        return True
