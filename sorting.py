# sorting functions for pixel sorter
# the sorts are from the lectures, but changed to sort pixels by brightness

count = 0  # number of comparisons the sort made


def brightness(pixel):
    # pixel is (red, green, blue)
    return (pixel[0] + pixel[1] + pixel[2]) / 3


def brighter(p1, p2):
    # t if p1 brighter than p2
    global count
    count = count + 1
    return brightness(p1) > brightness(p2)


# insertion sort
def insertion_sort(a):
    n = len(a)
    i = 1
    while i < n:
        x = a[i]  # x is the value to insert
        j = i - 1
        while j >= 0 and brighter(a[j], x):
            a[j+1] = a[j]
            j -= 1
        a[j+1] = x  # do the insertion
        i += 1
    return a


# merge sort
def merge(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if brighter(left[i], right[j]):
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(a):
    # base case
    if len(a) <= 1:
        return a

    # divide
    mid = len(a) // 2
    left = a[:mid]
    right = a[mid:]

    # recursive calls
    left = merge_sort(left)
    right = merge_sort(right)

    # merge
    result = merge(left, right)
    return result


# quick sort (pivot = last element)
def partition(a, low, high):
    pivot = a[high]
    i = low - 1
    for j in range(low, high):
        if not brighter(a[j], pivot):
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i+1], a[high] = a[high], a[i+1]
    return i + 1


def quick_sort(a, low, high):
    if low < high:
        p = partition(a, low, high)
        quick_sort(a, low, p - 1)   # left part
        quick_sort(a, p + 1, high)  # right part
    return a


def sort_pixels(a, algorithm):
    if algorithm == "insertion sort (slow)":
        return insertion_sort(a)
    elif algorithm == "merge sort":
        return merge_sort(a)
    else:
        return quick_sort(a, 0, len(a) - 1)


# sorting a row of pixels
# pixels with brightness between low & high get sorted
def sort_row(row, low, high, algorithm):
    new_row = []
    group = []
    for pixel in row:
        if brightness(pixel) >= low and brightness(pixel) <= high:
            group.append(pixel)
        else:
            new_row = new_row + sort_pixels(group, algorithm)
            group = []
            new_row.append(pixel)
    new_row = new_row + sort_pixels(group, algorithm)
    return new_row
