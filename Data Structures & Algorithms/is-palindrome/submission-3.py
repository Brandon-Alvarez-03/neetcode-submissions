class Solution:
    def isPalindrome(self, s: str) -> bool:
        # use two pointers, one at either end and compare with each other
        # if they are not equal it cannot be a palindrome
        # the issue is addressing capitalization, spaces, punctuation, etc.
        # must verify if alphanumeric if not move index
        # must check lowered

        # step 1: set indices
        l, r = 0, len(s) - 1

        # step 2: create logic for moving passed non alnum chars
        while l < r:
            if not s[l].isalnum():
                # increment l and continue to top of loop
                l += 1
                continue
            if not s[r].isalnum():
                r -= 1
                continue

            # step 3: compare lowered chars once alnum true
            if s[l].lower() != s[r].lower():
                return False

            # step 4: increment each otherwise it wont increment unlist not alnum
            l += 1
            r -= 1
        return True
        
