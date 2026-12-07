class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, value):
        """Insert a new node at the end of the list."""
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
            return

        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def prepend(self, value):
        """Insert a new node at the beginning of the list."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def remove(self, node):
        """Remove a given node directly using its prev and next pointers."""
        if node is None:
            return

        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next

        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev

        node.prev = None
        node.next = None

    def display_forward(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def display_backward(self):
        values = []
        current = self.tail
        while current is not None:
            values.append(current.value)
            current = current.prev
        return values


# Example usage
dll = DoublyLinkedList()
dll.append(20)
dll.prepend(10)
dll.append(30)

print("Forward:", dll.display_forward())    # [10, 20, 30]
print("Backward:", dll.display_backward())  # [30, 20, 10]

dll.remove(dll.head.next)  # Removes node with value 20
print("After remove:", dll.display_forward())  # [10, 30]