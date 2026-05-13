arr = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input(f"Enter element {i+1}: "))
    arr.append(value)

print("\nOriginal Array:")
print(arr)

for i in range(1, n):
    j = i

    while j > 0 and arr[j] < arr[j - 1]:
        arr[j], arr[j - 1] = arr[j - 1], arr[j]
        j -= 1

print("\nSorted Array:")
print(arr)

"""
PSEUDOCODE - Iterative Insertion Sort:

FUNCTION InsertionSort_Iterative(array):
    n = length of array
    FOR i FROM 1 TO n:
        j = i
        WHILE j > 0 AND array[j] < array[j-1]:
            SWAP array[j] with array[j-1]
            j = j - 1
    PRINT sorted array
"""