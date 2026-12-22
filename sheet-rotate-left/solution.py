def rotate_left(nums: list[int], k: int) -> list[int]:
    """
    nums: list[int]
    k: int

    Returns list[int]: a new list rotated left by k places.
    """
    if not nums:
        return []
    if k == 0: return nums

    a = k%len(nums)

    return nums[a:]+nums[:a]
