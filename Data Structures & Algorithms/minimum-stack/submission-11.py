class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.mini = min(self.stack)


    def pop(self) -> None:
        self.stack.pop()
        if self.stack:
            self.mini = min(self.stack)

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.mini
