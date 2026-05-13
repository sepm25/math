def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2

        left = arr[:mid]
        right = arr[mid:]

        merge_sort(left)
        merge_sort(right)

        i = 0
        j = 0
        k = 0

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1

            k += 1

        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1


arr = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input(f"Enter element {i+1}: "))
    arr.append(value)

print("\nOriginal Array:")
print(arr)

merge_sort(arr)

print("\nSorted Array:")
print(arr)

"""
PSEUDOCODE - Merge Sort Algorithm:

FUNCTION MergeSort(array):
    IF length(array) > 1:
        mid = length(array) / 2
        left = array[0...mid]
        right = array[mid...end]
        
        MergeSort(left)
        MergeSort(right)
        
        Merge left and right into array:
            i = 0, j = 0, k = 0
            WHILE i < length(left) AND j < length(right):
                IF left[i] < right[j]:
                    array[k] = left[i]
                    i++
                ELSE:
                    array[k] = right[j]
                    j++
                k++
            
            Copy remaining elements from left and right
"""