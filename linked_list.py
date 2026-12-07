class Node:
    def __init__(self, value):
        self.value =value
        self.next =None

#creating hte nodes 
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
head = node1
#linking the lists
node1.next =node2
node2.next = node3


# roming in the linkedlist

current = head
while current is not None:
    print(current.value)
    current = current.next

# append in beginning of the linked list

new_node = Node(5)
new_node.next = head
head = new_node
