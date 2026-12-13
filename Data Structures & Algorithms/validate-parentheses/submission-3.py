class Solution:
    def isValid(self, s: str) -> bool:
        # using a stack
        # questions: closing brackets as keys?
        # what dow e know about this problem/ what are our constraints?
        mapping = {'}':'{', ']':'[', ')':'('}
        stack = []
        # we know that this is not a palindrom validation problem
        for char in s:
            if char in mapping: # is this check just to ensure the character is a closed or opening bracket as specified int he problem? is that the only reason?
                if stack and stack[-1] == mapping[char]: # if stack is checking if the stack is empty. why? stack[-1] is checking that there is already an opening bracket to match the current closing bracket that we have verified is in mapping as a key?
                    stack.pop() # then we remove that opening bracket and move on from the closing bracket and call that a solid pair? 
                else:
                    return False # returning false would mean the stack was empty meaning theres no matching bracket so it was already removed or never existed OR that ther is some bracket in there but it is not the proper match for the urrent bracket?
            else:
                stack.append(char) # basically if we are appending it means it was an opening bracket? which is why if char was not in mapping because its a value? so technically it is in mapping but as a value not a key?

        return not stack # this part means if the stack is empty it would be falsy so return True because an empty stack in this solution means valid closing pairs and if the stack were not empty that would mean it's truthy so we want to return False because a stack with any item in it means that it only has some sequence of open brackets that never encountered their close?

