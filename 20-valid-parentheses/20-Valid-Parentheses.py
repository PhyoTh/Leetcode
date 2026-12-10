class Solution:
    def isValid(self, s: str) -> bool:
        parens = {'(': ')', '{': '}', '[': ']'}
        stack = []
        for char in s:
            if char in parens:
                stack.append(char)
            else:
                if not stack or parens[stack[-1]] != char:
                    return False
                stack.pop()

        return not stack