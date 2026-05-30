

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedQueue:
    def __init__(self):
        self.front_node = None
        self.rear_node = None
        self._size = 0

    def enqueue(self, data):
        new_node = Node(data)
        if self.rear_node is None:
            self.front_node = new_node
            self.rear_node = new_node
        else:
            self.rear_node.next = new_node
            self.rear_node = new_node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        data = self.front_node.data
        self.front_node = self.front_node.next
        if self.front_node is None:
            self.rear_node = None
        self._size -= 1
        return data

    def front(self):
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self.front_node.data

    def is_empty(self):
        return self.front_node is None

    def size(self):
        return self._size

    def display(self):
        items = []
        current = self.front_node
        while current:
            items.append(str(current.data))
            current = current.next
        return "front -> " + " -> ".join(items) + " -> rear" if items else "Empty"


if __name__ == "__main__":
    q = LinkedQueue()
    for v in [1, 2, 3, 4, 5]:
        q.enqueue(v)
    print("Queue:", q.display())
    print("Front:", q.front())
    print("Dequeue:", q.dequeue())
    print("Dequeue:", q.dequeue())
    print("Queue now:", q.display())
    print("Size:", q.size())
