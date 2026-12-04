class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []
        

    def push(self, val: int) -> None:
        if not self.min_stack:
            self.min_stack.append(val)
        elif self.min_stack[-1] >= val:
            self.min_stack.append(val)
        self.stack.append(val)
        # print(self.stack, self.min_stack, "push")

    def pop(self) -> None:
        pop_val = self.stack.pop()
        if self.min_stack[-1] == pop_val:
            self.min_stack.pop()
        # print(self.stack, self.min_stack, "pop")

        

    def top(self) -> int:
        # print(self.stack, self.min_stack, self.stack[-1], "top")
        return self.stack[-1]
        
        

    def getMin(self) -> int:
        # print(self.stack, self.min_stack, self.min_stack[-1], "get_min")
        return self.min_stack[-1]
