class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) == 1:
            return True

        def isAlphaNumeric(s):
            res = ''
            for char in s:
                if char.isalnum():
                    res += char
                else: continue
            return res
        
        stripped_string = isAlphaNumeric(s.lower())
        i = 0
        j = len(stripped_string) - 1
        while i < j:
            if stripped_string[i] != stripped_string[j]:
                return False
            
            i += 1
            j -= 1
        return True
