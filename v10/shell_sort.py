
def shell_sort(arr):
    arr = arr[:]
    n = len(arr)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap //= 2

    return arr


def shell_sort_knuth(arr):
    arr = arr[:]
    n = len(arr)
    gap = 1
    while gap < n // 3:
        gap = 3 * gap + 1

    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap //= 3

    return arr


data = [38, 27, 43, 3, 9, 82, 10, 1, 56, 17]
print("Original:        ", data)
print("Shell (n/2 gaps):", shell_sort(data))
print("Shell (Knuth):   ", shell_sort_knuth(data))

print("Empty:           ", shell_sort([]))
print("Single:          ", shell_sort([42]))
print("Reverse:         ", shell_sort([5, 4, 3, 2, 1]))
