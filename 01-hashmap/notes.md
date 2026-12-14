# Session 1: Hashmap / counting

Date: Dec 14, 2026

## Concept
- A hashmap stores key -> value pairs. In Python: `dict` (and `set` for keys only).
- Hashing makes lookup and insert O(1) on average. `x in my_list` is O(n).
- Trade-off: use extra memory to save time.

## Signals
- "Have I seen this before?" (pairs, duplicates)
- "How many times?" (frequencies, anagrams)
- "Group these by a shared key"
- Brute force is a nested loop, O(n^2), and extra memory is allowed -> one pass, O(n)

## Worked example: LC 1 Two Sum (`two_sum.py`)
- For each x, its partner must be `target - x` (the complement).
  Ask: "have I already seen the complement?"
- Store value -> index while walking the list.
- Check before storing x. Otherwise x can pair with itself:
  `[3, 2, 4]`, target 6 would return `[0, 0]`.
- Brute force O(n^2) time, O(1) space -> hashmap O(n) time, O(n) space.

## Practice: LC 242 Valid Anagram (`valid_anagram.py`)
- Count the letters of both strings and compare the counts.
- Check lengths first: different lengths can't be anagrams, O(1).
- Time O(n). Space O(1) for lowercase English (at most 26 keys), not O(n).
- Plain-dict count: `counter[letter] = counter.get(letter, 0) + 1`
- Other approach: sort both strings and compare, O(n log n).
- Open follow-up: solve it with one dict instead of two.

## Python idioms
- `collections.Counter` counts items in one line.
- `dict.get(key, default)` reads a key without failing when it's missing.
- `enumerate(nums)` gives index and value together.

## Mistakes to remember
- Copied a docstring from another file without updating it.
- Wrote an edge-case check but no test that runs it.

## Self-check questions
1. Why is `x in my_set` faster than `x in my_list`?
2. In Two Sum, what goes wrong if you store x before checking for its complement?
3. Why is Valid Anagram's space O(1), not O(n), under LeetCode's constraints?
4. What changes if the strings can contain any Unicode character?
5. How would you solve Valid Anagram with one dict?
