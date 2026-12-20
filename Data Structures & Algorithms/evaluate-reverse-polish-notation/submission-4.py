class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def compute(a, operator, b):
            if operator == "+":
                return a + b
            elif operator == "-":
                return a - b
            elif operator == "*":
                return a * b
            else:
                return int(a / b)
        
        queue = []
        operators = {"+", "-", "*", "/"}

        for i in tokens:
            if i not in operators:
                queue.append(int(i))
            else:
                a = queue.pop() # second
                b = queue.pop() # first                
                queue.append(compute(b, i, a))

        return queue.pop()

