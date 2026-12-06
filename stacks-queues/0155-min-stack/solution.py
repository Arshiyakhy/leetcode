"""
155. Min Stack
https://leetcode.com/problems/min-stack/
"""


class MinStack:

    def __init__(self):
        self.stack = []
        self.min = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        if not self.min:
            self.min.append(value)
        else:
            if self.stack[-1] <= self.min[-1]:
                self.min.append(value)

    def pop(self) -> None:
        if self.stack[-1] == self.min[-1]:
            self.min.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min[-1]



if __name__ == "__main__":
    s = MinStack()
    s.push(-2)
    s.push(0)
    s.push(-3)
    print(s.getMin())  # -3
    s.pop()
    print(s.top())     # 0
    print(s.getMin())  # -2
