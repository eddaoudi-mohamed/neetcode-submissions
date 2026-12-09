class MinStack:

    def __init__(self):
        self.stack = []
        self.minlist = []
        

    def push(self, val: int) -> None:
            self.stack.append(val)
            self.minlist.append(val)
            self.minlist.sort()
            
    def pop(self) -> None:
        value =  self.stack.pop()
        self.minlist.remove(value)
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.minlist[0]
        
