class ArrayDS:
    def __init__(self):
        self.arr = []

    def create(self):
        n = int(input("Enter number of elements: "))
        for i in range(n):
            val = int(input(f"Enter element {i+1}: "))
            self.arr.append(val)

    def insert(self, pos, value):
        self.arr.insert(pos, value)

    def search(self, value):
        if value in self.arr:
            print("Element found at position", self.arr.index(value))
        else:
            print("Element not found")

    def delete(self, pos):
        self.arr.pop(pos)

    def update(self, pos, value):
        self.arr[pos] = value

    def reverse(self):
        self.arr.reverse()

    def display(self):
        print("Array:", self.arr)


a = ArrayDS()

a.create()
a.display()

a.insert(2, 99)
print("\nAfter Insert:")
a.display()

a.search(99)

a.delete(1)
print("\nAfter Delete:")
a.display()

a.update(1, 50)
print("\nAfter Update:")
a.display()

a.reverse()
print("\nAfter Reverse:")
a.display()

"""
PSEUDOCODE - Array Operations:

CLASS ArrayDS:
    CREATE:
        Read n elements and store in array
    
    INSERT(position, value):
        Insert value at given position
    
    SEARCH(value):
        Find and return index of value
    
    DELETE(position):
        Remove element at position
    
    UPDATE(position, value):
        Modify element at position
    
    REVERSE:
        Reverse the array order
    
    DISPLAY:
        Print all elements
"""



