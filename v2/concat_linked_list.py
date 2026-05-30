

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def concat(self, other):
        """Concatenate other LinkedList onto end of this one."""
        if not self.head:
            self.head = other.head
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = other.head

    def display(self):
        items = []
        current = self.head
        while current:
            items.append(str(current.data))
            current = current.next
        return " -> ".join(items) if items else "Empty"


a = LinkedList()
for v in [1, 2, 3]:
    a.append(v)
b = LinkedList()
for v in [4, 5, 6]:
    b.append(v)
print("List A:", a.display())
print("List B:", b.display())
a.concat(b)
print("Concatenated:", a.display())
