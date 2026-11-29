class MinStack:

    def __init__(self):
        self.values = []   
        self.mins = []

    def push(self, val: int) -> None:
        last_min = self.mins[-1] if self.mins else float("inf")
        new_min = min(last_min, val)
        self.values.append(val)
        self.mins.append(new_min)

    def pop(self) -> None:
        self.values.pop()
        self.mins.pop()

    def top(self) -> int:
        return self.values[-1]

    def getMin(self) -> int:
        return self.mins[-1]
