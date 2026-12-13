class Solution:
    def isValid(self, s: str) -> bool:
        # using a stack
        # questions: closing brackets as keys?
        # what dow e know about this problem/ what are our constraints?
        mapping = {'}':'{', ']':'[', ')':'('}
        stack = []
        # we know that this is not a palindrom validation problem
        for char in s:
            if char in mapping:
                if stack and stack[-1] == mapping[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)

        return not stack

