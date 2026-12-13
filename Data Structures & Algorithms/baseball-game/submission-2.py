class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score_stack = []
        for i in range(len(operations)):
            if operations[i] == "+" and len(score_stack) >= 2:
                score_stack.append(sum(score_stack[-2:]))
            if operations[i] == "D" and len(score_stack) >= 1:
                score_stack.append(2 * score_stack[-1])
            if operations[i] == "C":
                score_stack.pop()
            try:
                score_stack.append(int(operations[i]))
            except:
                continue
        return sum(score_stack)
            

        
