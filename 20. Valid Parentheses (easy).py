# SOLUTION 1
# ------------------ O(N) TC ----------- O(N) SC --------

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c == '(':
                stack.append(')')
            elif c == '{':
                stack.append('}')
            elif c == '[':
                stack.append(']')
            elif c == ')':
                if stack and stack[-1] == ')':
                    stack.pop()
                else:
                    return False
            elif c == '}':
                if stack and stack[-1] == '}':
                    stack.pop()
                else:
                    return False
            elif c == ']':
                if stack and stack[-1] == ']':
                    stack.pop()
                else:
                    return False
            
        return len(stack) == 0


# SOLUTION 2
# ------------------ O(N) TC ----------- O(N) SC --------

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {'(': ')', '{': '}', '[': ']'}

        for c in s:
            if c in pairs:
                stack.append(pairs[c])
            else:
                if not stack or stack.pop() != c:
                    return False

        return not stack
