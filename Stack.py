class Stack:
    def __init__(self):
        self.stack = []

    def create(self):
        n = int(input("Enter number of elements: "))

        for i in range(n):
            value = int(input(f"Enter element {i+1}: "))
            self.push(value)

    def push(self, value):
        self.stack.append(value)

    def pop(self):
        if len(self.stack) == 0:
            print("Stack Underflow")
        else:
            removed = self.stack.pop()
            print("Deleted Element:", removed)

    def search(self, value):
        if value in self.stack:
            pos = len(self.stack) - 1 - self.stack[::-1].index(value)
            print("Element found at position", pos)
        else:
            print("Element not found")

    def update(self, pos, value):
        self.stack[pos] = value

    def display(self):
        print("Stack:", self.stack)


s = Stack()

s.create()

print("\nOriginal Stack:")
s.display()

s.push(99)
print("\nAfter Push:")
s.display()

s.search(99)

s.pop()
print("\nAfter Pop:")
s.display()

s.update(1, 50)
print("\nAfter Update:")
s.display()

"""
PSEUDOCODE - Stack Data Structure:

CLASS Stack:
    PUSH(value):
        Add element to top of stack
    
    POP():
        Remove and return top element
        IF stack is empty: Print "Stack Underflow"
    
    SEARCH(value):
        Check if element exists in stack
    
    UPDATE(position, value):
        Modify element at position
    
    DISPLAY:
        Print all elements in stack

MAIN:
    Create stack
    Perform create, push, search, pop, update, display operations
"""