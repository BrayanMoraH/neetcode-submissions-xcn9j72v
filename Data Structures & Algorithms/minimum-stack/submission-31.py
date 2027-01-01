class MinStack:

    def __init__(self):
        self.min_stack = []
        self.my_stack = []

    def push(self, val: int) -> None:
        self.my_stack.append(val)

        if not self.min_stack:
            self.min_stack.append(val)
        elif val <= self.min_stack[-1]:
            self.min_stack.append(val)


    def pop(self) -> None:
        current_value = self.my_stack.pop()

        if current_value == self.min_stack[-1]:
            self.min_stack.pop()
        

    def top(self) -> int:
        return self.my_stack[-1]
        

    def getMin(self) -> int:
        return self.min_stack[-1]

        
