

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
            return
        current = self.head
        while current.next != self.head:
            current = current.next
        current.next = new_node
        new_node.next = self.head

    def delete(self, data):
        if not self.head:
            return
        if self.head.data == data:
            current = self.head
            while current.next != self.head:
                current = current.next
            if self.head == self.head.next:
                self.head = None
            else:
                current.next = self.head.next
                self.head = self.head.next
            return
        current = self.head
        while current.next != self.head and current.next.data != data:
            current = current.next
        if current.next != self.head:
            current.next = current.next.next

    def display(self, limit=20):
        if not self.head:
            return "Empty"
        items = []
        current = self.head
        count = 0
        while count < limit:
            items.append(str(current.data))
            current = current.next
            count += 1
            if current == self.head:
                break
        return " -> ".join(items) + " -> (head)"


cll = CircularLinkedList()
for v in [1, 2, 3, 4, 5]:
    cll.append(v)
print("Circular list:", cll.display())
cll.delete(3)
print("After deleting 3:", cll.display())
cll.delete(1)
print("After deleting head (1):", cll.display())
