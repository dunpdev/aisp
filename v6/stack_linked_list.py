
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedStack:
    def __init__(self):
        self.top = None
        self._size = 0

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        data = self.top.data
        self.top = self.top.next
        self._size -= 1
        return data

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from empty stack")
        return self.top.data

    def is_empty(self):
        return self.top is None

    def size(self):
        return self._size

    def display(self):
        items = []
        current = self.top
        while current:
            items.append(str(current.data))
            current = current.next
        return "top -> " + " -> ".join(items) if items else "Empty"


s = LinkedStack()
for v in [10, 20, 30, 40]:
    s.push(v)
print("Stack:", s.display())
print("Peek:", s.peek())
print("Pop:", s.pop())
print("Pop:", s.pop())
print("Stack now:", s.display())
print("Size:", s.size())
