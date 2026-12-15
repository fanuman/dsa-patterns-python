"""LC 125 Valid Palindrome (Easy). Pattern: Two pointers (opposite ends).

A phrase is a palindrome if, after converting it to lowercase and removing
all characters that aren't letters or digits, it reads the same forward and
backward. Given a string s, return True if it is a palindrome.

Example: "A man, a plan, a canal: Panama" -> True
Example: "race a car" -> False
"""


def is_palindrome_simple(s: str) -> bool:
    """Clean, then compare with the reverse. Time O(n), space O(n)."""
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]


def is_palindrome(s: str) -> bool:
    """Two pointers from both ends, skipping non-alphanumerics. Time O(n), space O(1)."""
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():   # skip from the left
            left += 1
        while left < right and not s[right].isalnum():  # skip from the right
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


if __name__ == "__main__":
    cases = [
        ("A man, a plan, a canal: Panama", True),  # classic example
        ("race a car", False),                     # mismatch in the middle
        ("", True),                                # empty string
        (" ", True),                               # only a space: empty after cleaning
        (".,!", True),                             # only punctuation
        ("0P", False),                             # digit vs letter: '0' != 'p'
        ("a.B,a", True),                           # mixed case and punctuation
    ]
    for s, expected in cases:
        assert is_palindrome_simple(s) == expected, s
        assert is_palindrome(s) == expected, s
    print("All tests passed")
