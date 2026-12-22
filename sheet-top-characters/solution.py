def top_characters(s: str, k: int) -> list[list]:
    """
    s: str
    k: int

    Returns list[list]: the k most frequent characters as [char, count] pairs.
    """
    from collections import Counter
    Seen = Counter(s)
    ranked = sorted(Seen.items(), key = lambda p:(-p[1],p[0]))
    return [[w,c] for w,c in ranked[:k]]
