def bubble_sort(arr: list) -> list:
    """Bubble sort"""
    arr_copy = arr.copy()
    for j in range(len(arr_copy) - 1):
        for i in range(len(arr_copy) - j - 1):
            if arr_copy[i + 1] < arr_copy[i]:
                arr_copy[i], arr_copy[i + 1] = arr_copy[i + 1], arr_copy[i]
    return arr_copy


def quick_sort(arr: list) -> list:
    """Quick sort"""
    if len(arr) <= 1:
        return arr

    arr_copy = arr.copy()
    pivot = arr_copy[(len(arr_copy)) // 2]

    less = []
    equal = []
    greater = []

    for i in arr_copy:
        if i < pivot:
            less.append(i)
        elif i > pivot:
            greater.append(i)
        else:
            equal.append(i)

    return quick_sort(less) + equal + quick_sort(greater)
