def insert_sort(arr: list, k: int):
    """_summary_

    Write a Θ(n) algorithm that sorts n distinct integers, ranging in size between 1
    and kn inclusive, where k is a constant positive integer. (Hint: Use a knelement
    array.)
    插入排序法
    """
    map = [0] * (k * len(arr) + 1)

    for x in arr:
        map[x] += 1
    sorted_arr = []
    for x in arr:
        if x is 1:
            sorted_arr.append(x)

    print(sorted_arr)
