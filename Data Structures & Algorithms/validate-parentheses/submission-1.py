class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1:
            return False
        else:
            stack = []
            for char in s:
                if char == '[' or char == '(' or char == '{':
                    stack.append(char)
                else:
                    if char == "]" and len(stack)!= 0 and stack[-1] == '[':
                        stack.pop()
                    elif char == ")" and len(stack)!= 0 and stack[-1] == '(':
                        stack.pop()
                    elif char == "}" and len(stack)!= 0 and stack[-1] == '{':
                        stack.pop()
                    else:
                        return False
            
            if len(stack) == 0:
                return True
            return False