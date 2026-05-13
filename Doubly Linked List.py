class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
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
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    def insert(self, pos, value):
        new_node = Node(value)

        if pos == 0:
            new_node.next = self.head

            if self.head:
                self.head.prev = new_node

            self.head = new_node
            return

        temp = self.head

        for i in range(pos - 1):
            temp = temp.next

        new_node.next = temp.next
        new_node.prev = temp

        if temp.next:
            temp.next.prev = new_node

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

            if self.head:
                self.head.prev = None

            return

        temp = self.head

        for i in range(pos):
            temp = temp.next

        temp.prev.next = temp.next

        if temp.next:
            temp.next.prev = temp.prev

    def update(self, pos, value):
        temp = self.head

        for i in range(pos):
            temp = temp.next

        temp.data = value

    def reverse(self):
        temp = None

        current = self.head

        while current:
            temp = current.prev
            current.prev = current.next
            current.next = temp
            current = current.prev

        if temp:
            self.head = temp.prev

    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next

        print("None")


dll = DoublyLinkedList()

dll.create()

print("\nOriginal Doubly Linked List:")
dll.display()

dll.insert(2, 99)
print("\nAfter Insert:")
dll.display()

dll.search(99)

dll.delete(1)
print("\nAfter Delete:")
dll.display()

dll.update(1, 50)
print("\nAfter Update:")
dll.display()

dll.reverse()
print("\nAfter Reverse:")
dll.display()






"""
PSEUDOCODE - Doubly Linked List Operations:

CLASS Node:
    data
    next pointer
    previous pointer

CLASS DoublyLinkedList:
    INSERT_AT_END(value):
        Create node with next and prev pointers
        Traverse to end, attach node
    
    INSERT(position, value):
        Navigate to position
        Maintain both next and prev connections
    
    SEARCH(value):
        Traverse, find matching node, return position
    
    DELETE(position):
        Find node, update prev.next and next.prev
    
    UPDATE(position, value):
        Navigate to position, modify data
    
    REVERSE:
        Traverse, swap next and prev pointers for each node
        Update head to last node
"""