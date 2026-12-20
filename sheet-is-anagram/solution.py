def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b use exactly the same letters."""
    # TODO: write your solution here
    from collections import Counter

    return Counter(a) == Counter(b)
