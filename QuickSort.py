def quick_sort(arr, l, r):
    if l >= r - 1:
        return

    pivot = arr[l]
    y = l + 1

    for g in range(l + 1, r):
        if arr[g] < pivot:
            arr[y], arr[g] = arr[g], arr[y]
            y += 1

    arr[l], arr[y - 1] = arr[y - 1], arr[l]

    quick_sort(arr, l, y - 1)
    quick_sort(arr, y, r)


arr = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input(f"Enter element {i+1}: "))
    arr.append(value)

print("\nOriginal Array:")
print(arr)

quick_sort(arr, 0, len(arr))

print("\nSorted Array:")
print(arr)

"""
PSEUDOCODE - Quick Sort Algorithm:

FUNCTION QuickSort(array, left, right):
    IF left >= right - 1:
        RETURN
    
    pivot = array[left]
    y = left + 1
    
    FOR g FROM left+1 TO right:
        IF array[g] < pivot:
            SWAP array[y] with array[g]
            y++
    
    SWAP array[left] with array[y-1]
    QuickSort(array, left, y-1)
    QuickSort(array, y, right)
"""