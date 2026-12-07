class Node:
    def __init__(self,value):
        self.value = value
        self.next = None
        self.prev = None
class DoubleLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self ,value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
            return
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node
    def prepend(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node 
    def remove(self, node):
        if node is None:
            return 
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail =node.prev


        node.prev = None
        node.next = None
    def display_forward (self):
        values=[]
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def display_backward(self ):
        values = []
        current = self.tail
        while current is not None :
            values.append(current.value)
            current = current.prev
        return values



# example usage  
dll = DoubleLinkedList()
dll = DoubleLinkedList()
dll = DoubleLinkedList()
dll.append(20)
dll.prepend(10)
dll.append(30)
print(dll.display_forward())
print(dll.display_backward())
dll.remove(dll.head)
print(dll.display_forward())