"""_summary_
找出陣列中的最小值和最大值，使用1.5n的比較次數。
"""


def find_min_max(arr):
    n = len(arr)

    if n == 0:
        return None, None

    min_val = None
    max_val = None
    start_index = 0

    if n % 2 == 1:
        min_val = arr[0]
        max_val = arr[0]
        start_index = 1
    else:
        if arr[0] < arr[1]:
            min_val = arr[0]
            max_val = arr[1]
        else:
            min_val = arr[1]
            max_val = arr[0]
        start_index = 2

    i = start_index
    while i < n - 1:
        a = arr[i]
        b = arr[i + 1]

        if a < b:
            local_min = a
            local_max = b
        else:
            local_min = b
            local_max = a

        if local_min < min_val:
            min_val = local_min

        if local_max > max_val:
            max_val = local_max

        i += 2

    return min_val, max_val


# test areas

array_odd = [12, 5, 8, 20, 3]
min_odd, max_odd = find_min_max(array_odd)
print(f"陣列: {array_odd}")
print(f"最小值: {min_odd}, 最大值: {max_odd}")
