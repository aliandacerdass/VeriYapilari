class Node:

    def __init__(self, data):
        self.data = data
        self.next = None

node = Node(10)

print(node.data)
print(node.next)

node1 = Node(10)
node2 = Node(20)

node1.next = node2

print(node1.data)
print(node1.next.data)

node3 = Node(30)

node2.next = node3

print(node1.next.next.data)