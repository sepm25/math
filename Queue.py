class Queue:
    def __init__(self):
        self.queue = []

    def create(self):
        n = int(input("Enter number of elements: "))

        for i in range(n):
            value = int(input(f"Enter element {i+1}: "))
            self.enqueue(value)

    def enqueue(self, value):
        self.queue.append(value)

    def dequeue(self):
        if len(self.queue) == 0:
            print("Queue Underflow")
        else:
            removed = self.queue.pop(0)
            print("Deleted Element:", removed)

    def search(self, value):
        if value in self.queue:
            print("Element found at position", self.queue.index(value))
        else:
            print("Element not found")

    def update(self, pos, value):
        self.queue[pos] = value

    def display(self):
        print("Queue:", self.queue)


q = Queue()

q.create()

print("\nOriginal Queue:")
q.display()

q.enqueue(99)
print("\nAfter Enqueue:")
q.display()

q.search(99)

q.dequeue()
print("\nAfter Dequeue:")
q.display()

q.update(1, 50)
print("\nAfter Update:")
q.display()

"""
PSEUDOCODE - Queue Data Structure:

CLASS Queue:
    ENQUEUE(value):
        Add element to rear of queue
    
    DEQUEUE():
        Remove element from front
        IF queue is empty: Print "Queue Underflow"
    
    SEARCH(value):
        Check if element exists
    
    UPDATE(position, value):
        Modify element at position
    
    DISPLAY:
        Print all elements in queue

MAIN:
    Create queue
    Perform create, enqueue, search, dequeue, update, display operations
"""