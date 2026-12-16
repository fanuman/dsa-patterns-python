"""LC 3 Longest Substring Without Repeating Characters (Medium). Pattern: Sliding window.

Given a string s, return the length of the longest substring (characters next
to each other in s) that has no repeated characters.

Example: "abcabcbb" -> 3  ("abc")
Example: "bbbbb" -> 1     ("b")
Example: "pwwkew" -> 3    ("wke"; "pwke" is not a substring)
"""


def length_of_longest_substring(s: str) -> int:
    
    max_substr_len = 0
    window = set()

    left = 0
    right = 0

    while right < len(s):
        if s[right] not in window:
            window.add(s[right])
            right += 1
            max_substr_len = max(max_substr_len, len(window))
        else:
            window.remove(s[left])
            left += 1
            

    return max_substr_len


if __name__ == "__main__":
    cases = [
        ("abcabcbb", 3),
        ("bbbbb", 1),
        ("pwwkew", 3),
        ("a", 1),
        ("", 0),

    ]
    for s, expected in cases:
        assert length_of_longest_substring(s) == expected, s
    print("All tests passed")