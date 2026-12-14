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

---

# Session 2: Hashmap / grouping by key

Date: Dec 14, 2026

## Concept
- Dict values can be lists, so a dict can sort items into groups.
- `defaultdict(list)` creates an empty list the first time a key is used.
- Keys must be hashable: str, int and tuple are fine; list is not (it can change).
- Signal: "group items by something they share". The hard part is choosing the key.

## Worked example: LC 49 Group Anagrams (`group_anagrams.py`)
- Key = sorted letters: "eat", "tea", "ate" -> "aet".
- Faster key = tuple of 26 letter counts, using `ord(ch) - ord("a")`.
- Brute force O(n^2 * k) -> sorted key O(n * k log k) -> count key O(n * k).
- Constants like 26 drop out of Big O because they don't grow with the input.
- When output order doesn't matter, normalize before comparing in tests.

## Practice: LC 128 Longest Consecutive Sequence (`longest_consecutive.py`)
- Put all numbers in a set first, then walk up (x + 1, x + 2, ...) and count.
- First version was O(n^2): it re-walked the same run from every number in it.
- Fix: only walk when `n - 1` is not in the set, i.e. n starts a run.
- Each number is touched at most twice -> O(n) time, O(n) space.
- A nested loop is not automatically O(n^2): count total work (amortized analysis).
- Measured: old version 16.3 s on 20,000 numbers; new version 0.04 s on 200,000.

## Mistakes to remember
- Started the max at 1, so `[]` returned 1 instead of 0.
- Needed 3 hints for the "start of a run" idea. Re-solve on Dec 21.

## Self-check questions
1. Why can't a list be a dict key, and what do you use instead?
2. What key groups anagrams together, and what's a faster alternative?
3. In Longest Consecutive Sequence, how do you know n starts a run?
4. The final solution has a while loop inside a for loop. Why is it O(n)?
5. What should `longest_consecutive([])` return, and why was it easy to get wrong?
