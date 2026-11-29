# SOLUTION 1
# ------------------ O(n) TC ----------- O(n) SC --------

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token in "+-*/":   # (OR)         if t not in ('+', '-', '*', '/'): 
                b = stack.pop()
                a = stack.pop()

                if token == "+":
                    stack.append(a + b)
                elif token == "-":
                    stack.append(a - b)
                elif token == "*":
                    stack.append(a * b)
                else:
                    stack.append(int(a / b))
            else:
                stack.append(int(token))

        return stack[-1]


# SOLUTION 2
# ------------------ O(n) TC ----------- O(n) SC --------

class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []

        for t in tokens:
            
            if t.isdecimal():
                stack.append(int(t))

            elif t == '*':
                a = stack.pop()
                b = stack.pop()
                stack.append(int(a*b))

            elif t == '/':
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b/a))

            elif t == '+':
                a = stack.pop()
                b = stack.pop()
                stack.append(int(a+b))

            elif t == '-':
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b-a))
            
            else:
                stack.append(int(t))
            
        return int(stack[-1])
            
