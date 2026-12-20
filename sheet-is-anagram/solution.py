def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b use exactly the same letters."""
    # TODO: write your solution here
    s1 = {}
    for i in a:
        s1[i] = s1.get(i,0)+1
    s2 = {}
    for i in b:
        s2[i] = s2.get(i,0)+1

    return s1 == s2
