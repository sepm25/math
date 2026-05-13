def insertion_sort(arr, n):
    if n <= 1:
        return

    insertion_sort(arr, n - 1)

    j = n - 1

    while j > 0 and arr[j] < arr[j - 1]:
        arr[j], arr[j - 1] = arr[j - 1], arr[j]
        j -= 1


arr = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input(f"Enter element {i+1}: "))
    arr.append(value)

print("\nOriginal Array:")
print(arr)

insertion_sort(arr, n)

print("\nSorted Array:")
print(arr)

"""
PSEUDOCODE - Recursive Insertion Sort:

FUNCTION InsertionSort_Recursive(array, n):
    IF n <= 1:
        RETURN
    
    InsertionSort_Recursive(array, n-1)
    
    j = n - 1
    WHILE j > 0 AND array[j] < array[j-1]:
        SWAP array[j] with array[j-1]
        j = j - 1
"""