# Session 5: Sliding window

Date: Dec 17, 2026

## Concept
- Two pointers moving in the same direction, marking a contiguous range [left, right].
- Update as the window slides (add what enters, remove what leaves) instead of
  recomputing every range.
- Fixed size: always k long, slides one step at a time.
- Variable size: right grows the window, left shrinks it when a rule breaks.
- Example: max sum of k consecutive numbers goes from O(n * k) to O(n).

## Signals
- "Contiguous subarray" or "substring"
- Longest, shortest, max or min of such a range
- A rule about the range: size k, at most k distinct, no repeats

## Worked example: LC 121 Best Time to Buy and Sell Stock (`best_time_to_buy_sell_stock.py`)
- left = buy day, right = sell day. right moves every day.
- Cheaper price than the buy day: jump left there. The old buy day can never give
  a better profit for any future sell day.
- `best` is stored separately, so moving left never loses a profit already found.
- Same algorithm, simpler view: track the minimum price so far.
- Brute force O(n^2) -> O(n) time, O(1) space.

## Practice: LC 3 Longest Substring Without Repeating Characters (`longest_substring_no_repeat.py`)
- Window = a substring with no repeats; a set holds its characters.
- s[right] not in the set: add it, move right, update the max.
- s[right] already in the set: remove s[left] from the set, move left. right stays
  until the duplicate is gone.
- Shrinking means two steps: remove from the set AND move left.
- Update the max after every addition, not only on a duplicate ("abc" has none).
- Time O(n): each character is added once and removed at most once (at most 2n steps).
- Space O(n), or more precisely O(min(n, alphabet size)): with ASCII the set never
  holds more than 128 characters.
- Follow-up: a dict of char -> last index lets left jump past the duplicate in one step.
- Stress test: 3,000 random strings, 0 mismatches.

## Mistakes to remember
- First plan started right at the second character, never added s[0].
- First plan only updated the max on a duplicate, so "abc" would return 0.
- Special-case `if len(s) == ...` checks at the top: start from an empty window instead.

## Self-check questions
1. What makes a problem a sliding window problem rather than plain two pointers?
2. In Best Time to Buy and Sell Stock, why is it safe to move left to a cheaper day?
3. In LC 3, what two things must happen when the window shrinks?
4. Why is LC 3 O(n) time even though left and right both move inside one loop?
5. Why is LC 3's space really O(1) for ASCII strings?
