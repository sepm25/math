def bubble_sort(arr, n):
    if n == 1:
        return

    for j in range(n - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

    bubble_sort(arr, n - 1)


arr = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input(f"Enter element {i+1}: "))
    arr.append(value)

print("\nOriginal Array:")
print(arr)

bubble_sort(arr, n)

print("\nSorted Array:")
print(arr)

"""
PSEUDOCODE - Recursive Bubble Sort:

FUNCTION BubbleSort_Recursive(array, n):
    IF n == 1:
        RETURN
    FOR j FROM 0 TO n-2:
        IF array[j] > array[j+1]:
            SWAP array[j] with array[j+1]
    BubbleSort_Recursive(array, n-1)

MAIN:
    READ n elements into array
    BubbleSort_Recursive(array, n)
"""