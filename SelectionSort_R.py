def selection_sort(arr, start):
    if start >= len(arr) - 1:
        return

    min_index = start

    for i in range(start + 1, len(arr)):
        if arr[i] < arr[min_index]:
            min_index = i

    arr[start], arr[min_index] = arr[min_index], arr[start]

    selection_sort(arr, start + 1)


arr = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input(f"Enter element {i+1}: "))
    arr.append(value)

print("\nOriginal Array:")
print(arr)

selection_sort(arr, 0)

print("\nSorted Array:")
print(arr)

"""
PSEUDOCODE - Recursive Selection Sort:

FUNCTION SelectionSort_Recursive(array, start):
    IF start >= length(array) - 1:
        RETURN
    
    min_index = start
    FOR i FROM start+1 TO length(array):
        IF array[i] < array[min_index]:
            min_index = i
    
    SWAP array[start] with array[min_index]
    SelectionSort_Recursive(array, start+1)
"""