'''
Alongside each element, I store the minimum of everything at or below it. So I keep a second stack in lockstep, push the smaller of the new value and the current min, pop both together, and get-min is just the top of that second stack.
'''

'''
Two fixes: say "amortized constant time" for append, not "average case", and mention the linear extra space.
'''

class MinStack:

    def __init__(self):
        self.stk = []
        self.minStk = []

    def push(self, val:int) -> None:
        self.stk.append(val)

        if self.minStk:
            self.minStk.append(min(self.minStk[-1], val))
        else:
            self.minStk.append(val)

    def pop(self) -> None:
        self.stk.pop()
        self.minStk.pop()

    def top(self) -> int:
        return self.stk[-1]

    def getMin(self) -> int:
        return self.minStk[-1]


# API Testing
minStk = MinStack()
minStk.push(3)
assert minStk.top() == 3, "(1) initial top is 3 after adding 3"
assert minStk.getMin() == 3, "(2) initial min is 3 after adding 3"
minStk.push(2)
minStk.push(5)
assert minStk.top() == 5, "(3) after adding 2 and 5 new top is 5"
assert minStk.getMin() == 2, "(4) after adding 2 and 5 new min is 2"
minStk.pop()
assert minStk.top() == 2, "(5) after popping 5, new top is 2"
minStk.pop()
assert minStk.getMin() == 3, "(6) after popping 5 and 2, new min is 3"