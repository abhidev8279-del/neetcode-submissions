def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    arr = []
    for i in lists:
        arr.extend(i)

    return sorted(arr)
