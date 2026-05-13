class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def create(self):
        n = int(input("Enter number of elements: "))
        for i in range(n):
            value = int(input(f"Enter element {i+1}: "))
            self.insert_at_end(value)

    def insert_at_end(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = new_node

    def insert(self, pos, value):
        new_node = Node(value)

        if pos == 0:
            new_node.next = self.head
            self.head = new_node
            return

        temp = self.head

        for i in range(pos - 1):
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node

    def search(self, value):
        temp = self.head
        pos = 0

        while temp:
            if temp.data == value:
                print("Element found at position", pos)
                return

            temp = temp.next
            pos += 1

        print("Element not found")

    def delete(self, pos):
        if pos == 0:
            self.head = self.head.next
            return

        temp = self.head

        for i in range(pos - 1):
            temp = temp.next

        temp.next = temp.next.next

    def update(self, pos, value):
        temp = self.head

        for i in range(pos):
            temp = temp.next

        temp.data = value

    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


sll = SinglyLinkedList()

sll.create()

print("\nOriginal Linked List:")
sll.display()

sll.insert(2, 99)
print("\nAfter Insert:")
sll.display()

sll.search(99)

sll.delete(1)
print("\nAfter Delete:")
sll.display()

sll.update(1, 50)
print("\nAfter Update:")
sll.display()

sll.reverse()
print("\nAfter Reverse:")
sll.display()

"""
PSEUDOCODE - Singly Linked List Operations:

CLASS Node:
    data
    next pointer

CLASS SinglyLinkedList:
    INSERT_AT_END(value):
        Create node, traverse to end, attach
    
    INSERT(position, value):
        Create node, navigate to position, insert
    
    SEARCH(value):
        Traverse list, find matching node, return position
    
    DELETE(position):
        Find node before target, unlink target node
    
    UPDATE(position, value):
        Navigate to position, modify data
    
    REVERSE:
        Traverse list, reverse all next pointers
        Update head to new first node
    
    DISPLAY:
        Traverse and print all nodes
"""