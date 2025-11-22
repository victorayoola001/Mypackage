def top_n(items, n):
    """
    Return the top n largest items in descending order.
    Egs:
        >>> top_n([8,3,2,7,4], 3)
        [8, 7, 3]
    """
    # simple validations
    if n <= 0:          # $n \le 0$
        return []
    if n >= len(items): # $n \ge |items|$
        return sorted(items, reverse=True)

    # work on a copy to avoid mutating the caller's list
    arr = list(items)

    # bubble only enough times to place the top n items at the end
    for i in range(n):
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    top_n_list = arr[-n:]
    return top_n_list[::-1]