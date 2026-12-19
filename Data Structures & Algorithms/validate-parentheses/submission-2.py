class Solution:
    def isValid(self, s: str) -> bool:
        check = {
            "{":"}",
            "[":"]",
            "(":")"
        }
        stack = []

        for i in s:
            if i in check:
                stack.append(i)
            elif i not in check:
                if not stack:
                    return False
                opposite = stack.pop()
                if check[opposite] != i:
                    return False

        return False if stack else True                
            