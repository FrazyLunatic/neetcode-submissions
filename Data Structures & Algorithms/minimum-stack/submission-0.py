class MinStack:

    def __init__(self):
        self.stack = []
        self.ValChecker = []
    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.ValChecker:
            self.ValChecker.append(val)
        else:
            self.ValChecker.append(min(val, self.ValChecker[-1]))   
    def pop(self) -> None:
        self.stack.pop()
        self.ValChecker.pop()
    def top(self) -> int:
        return self.stack[-1]
    def getMin(self) -> int:
        return self.ValChecker[-1]
