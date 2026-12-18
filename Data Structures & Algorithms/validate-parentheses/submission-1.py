class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        sets = { '(':')','[':']','{':'}' }
        for char in s:
            if char in sets:
                stack.append(char)
            else:
                if not stack:
                    return False
                if sets[stack.pop()] != char:
                    return False
        return len(stack) == 0

                

        