class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        
        for i in s:
            if i == "[" or i == "(" or i =="{":
                stack.append(i)
            elif not stack:
                return False
            elif i =="]":
                if stack.pop() !=  "[":
                    return False
            elif i ==")":
                if stack.pop() !=  "(":
                    return False
            elif i =="}":
                if stack.pop() !=  "{":
                    return False
        if not stack:
            return True
        else:
            return False
            