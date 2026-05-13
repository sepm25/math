arr = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input(f"Enter element {i+1}: "))
    arr.append(value)

print("\nOriginal Array:")
print(arr)

for i in range(n - 1):
    for j in range(n - 1 - i):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print("\nSorted Array:")
print(arr)

"""
PSEUDOCODE - Iterative Bubble Sort:

FUNCTION BubbleSort_Iterative(array):
    n = length of array
    FOR i FROM 0 TO n-2:
        FOR j FROM 0 TO n-2-i:
            IF array[j] > array[j+1]:
                SWAP array[j] with array[j+1]
    PRINT sorted array
"""