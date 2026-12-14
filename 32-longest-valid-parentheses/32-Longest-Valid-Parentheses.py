class Solution:
    '''
    ((())) ) (((())))
      6          8
    ()() ) ()(())
      4       6
    '''
    def longestValidParentheses(self, s: str) -> int:
        stack = []
        for i in range(len(s)):
            if s[i] == ')':
                if stack and s[stack[-1]] == '(':
                    stack.pop()
                    continue
                
            stack.append(i)
        
        max_length = 0
        prev = -1
        for i in range(len(stack)):
            max_length = max(max_length, stack[i] - 1 - prev)
            prev = stack[i]
        max_length = max(max_length, len(s) - 1 - prev)
        return max_length