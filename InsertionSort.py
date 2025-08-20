def insertion_sort(arr):

    for leftIndex in range(1, len(arr)):
        key = arr[leftIndex]   
        rightIndex = leftIndex - 1
        # Invariant: arr[0..leftIndex-1] is sorted
        while rightIndex >= 0 and arr[rightIndex] > key:
            arr[rightIndex + 1] = arr[rightIndex]
            rightIndex -= 1
        arr[rightIndex + 1] = key
    return arr

