arr = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input(f"Enter element {i+1}: "))
    arr.append(value)

print("\nOriginal Array:")
print(arr)

for i in range(len(arr)):
    min_index = i

    for j in range(i + 1, len(arr)):
        if arr[j] < arr[min_index]:
            min_index = j

    arr[i], arr[min_index] = arr[min_index], arr[i]

print("\nSorted Array:")
print(arr)

"""
PSEUDOCODE - Iterative Selection Sort:

FUNCTION SelectionSort_Iterative(array):
    n = length of array
    FOR i FROM 0 TO n-1:
        min_index = i
        FOR j FROM i+1 TO n:
            IF array[j] < array[min_index]:
                min_index = j
        SWAP array[i] with array[min_index]
    PRINT sorted array
"""