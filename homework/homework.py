def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -left - 1

arr = [3, 8, 12, 17, 25, 31, 40, 52]
target = 2
print(binary_search(arr, target))