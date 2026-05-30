

class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self.items.pop(0)

    def front(self):
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        return "front -> " + " <- ".join(str(i) for i in self.items) + " <- back"


q = Queue()
for v in ["A", "B", "C", "D"]:
    q.enqueue(v)
print("Queue:", q.display())
print("Front:", q.front())
print("Dequeue:", q.dequeue())
print("Dequeue:", q.dequeue())
print("Queue now:", q.display())
print("Size:", q.size())
