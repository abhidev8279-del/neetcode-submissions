def k_smallest(nums: list[int], k: int) -> list[int]:
    """
    nums: list[int]
    k: int

    Returns list[int]: the k smallest numbers in increasing order.
    """
    if k>=len(nums): return sorted(nums)
    if not nums:
        return []
    if k == 0: return []

    arr = sorted(nums)
    return arr[:k]
