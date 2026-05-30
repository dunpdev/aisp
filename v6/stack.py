

class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from empty stack")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        return " | ".join(str(i) for i in reversed(self.items)) + " <- top"


s = Stack()
for v in [1, 2, 3, 4]:
    s.push(v)
print("Stack:", s.display())
print("Peek:", s.peek())
print("Pop:", s.pop())
print("Stack now:", s.display())
print("Size:", s.size())
