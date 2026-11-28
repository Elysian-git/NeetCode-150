# SOLUTION 1
# ------------------ O(1) TC ----------- O(N) SC --------

class MinStack:
    
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, value: int) -> None:
        if self.min_stack:
            self.min_stack.append(min(self.min_stack[-1], value))
        else:
            self.min_stack.append(value)
        self.stack.append(value)

    def pop(self) -> None:
        stack_pop = self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
