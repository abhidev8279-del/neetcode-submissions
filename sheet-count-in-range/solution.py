def count_in_range(sorted_nums: list[int], queries: list[list[int]]) -> list[int]:
    """
    sorted_nums: list[int]
    queries: list[list[int]]

    For each [lo, hi], count the values v with lo <= v <= hi.

    Returns list[int].
    """
    from bisect import bisect_left, bisect_right
    arr = []
    for lo,hi in queries:
        arr.append(bisect_right(sorted_nums,hi) - bisect_left(sorted_nums,lo))

    return arr
