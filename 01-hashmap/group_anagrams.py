"""LC 49 Group Anagrams (Medium). Pattern: Hashmap / counting (group by key).

Given a list of strings, group the anagrams together. The groups can be
returned in any order.

Example: ["eat", "tea", "tan", "ate", "nat", "bat"]
         -> [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
"""
from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    """Key = the word's letters sorted. Time O(n * k log k), space O(n * k)."""
    groups = defaultdict(list)  # sorted word -> words with those letters
    for word in strs:
        key = "".join(sorted(word))  # "eat", "tea", "ate" -> "aet"
        groups[key].append(word)
    return list(groups.values())


def group_anagrams_count(strs: list[str]) -> list[list[str]]:
    """Key = 26 letter counts as a tuple. Time O(n * k), space O(n * k)."""
    groups = defaultdict(list)
    for word in strs:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1  # 'a' -> 0, 'b' -> 1, ...
        groups[tuple(counts)].append(word)  # tuple: lists can't be dict keys
    print("groups:", groups)
    return list(groups.values())


def normalize(groups: list[list[str]]) -> list[list[str]]:
    """Sort inside each group, then sort the groups, so order doesn't matter."""
    return sorted(sorted(g) for g in groups)


if __name__ == "__main__":
    cases = [
        (["eat", "tea", "tan", "ate", "nat", "bat"],
         [["ate", "eat", "tea"], ["nat", "tan"], ["bat"]]),  # basic
        ([""], [[""]]),                                   # one empty string
        (["a"], [["a"]]),                                 # one word
        (["aab", "aba", "abb"], [["aab", "aba"], ["abb"]]),  # same letters, different counts
        (["abc", "xyz"], [["abc"], ["xyz"]]),             # no anagrams at all
    ]
    for strs, expected in cases:
        assert normalize(group_anagrams(strs)) == normalize(expected), strs
        assert normalize(group_anagrams_count(strs)) == normalize(expected), strs
    print("All tests passed")
