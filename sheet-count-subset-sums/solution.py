def count_subset_sums(nums: list[int], k: int, target: int) -> int:
    """
    nums: list[int]
    k: int
    target: int

    Count the ways to choose k positions whose values add up to target.

    Returns int.
    """
    from itertools import combinations
    return sum(1 for group in combinations(nums,k) if sum(group) == target)
