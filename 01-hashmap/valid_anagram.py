"""LC 242 Valid Anagram (Easy). Pattern: Hashmap / counting.

Given two strings s and t, return True if t is an anagram of s, otherwise
False. An anagram uses exactly the same letters the same number of times,
in any order.

Example: s = "anagram", t = "nagaram" -> True
Example: s = "rat", t = "car" -> False
"""
from collections import Counter

def is_anagram(s: str, t: str) -> bool:

    if len(s) != len(t):
        return False
    
    s_count = Counter(s)
    t_count = Counter(t)

    return s_count == t_count


def make_counter(s):
    counter = {}
    for letter in s:
        counter[letter] = counter.get(letter, 0) + 1
    return counter


def is_anagram_dict(s, t):
    """Count letters with a plain dict. Time O(n), space O(1): at most 26 keys."""

    if len(s) != len(t):
        return False

    s_count = make_counter(s)
    t_count = make_counter(t)

    return s_count == t_count
    


if __name__ == "__main__":
    cases = [
        ("anagram", "nagaram", True),          # basic
        ("rat", "car", False),
        ("aab", "abb", False),
        ("", "", True),
        ("abc", "ab", False),   # different lengths -> early return

    ]
    for s, t, expected in cases:
        assert is_anagram(s, t) == expected
        assert is_anagram_dict(s, t) == expected
    print("All tests passed")
