# Session 3: Two pointers (opposite ends)

Date: Dec 16, 2026

## Concept
- Two indices into the same list or string, moved based on what you see.
- Opposite ends: start at both ends and move inward (compare ends, pairs in sorted data).
- Same direction: both start on the left at different speeds (in-place edits, linked lists).
- Usually O(n) time with O(1) extra space. A hashmap trades memory for speed;
  two pointers needs structure instead (sorted order, symmetry).

## Signals
- "Compare from both ends" (palindromes, reversing)
- Sorted input + "find a pair or triple with a given sum"
- "In place" or "O(1) extra space"

## Worked example: LC 125 Valid Palindrome (`valid_palindrome.py`)
- Simple version: clean the string, compare with `cleaned[::-1]`. O(n) time, O(n) space.
- Two pointers: skip non-alphanumerics from each side, compare lowercase. O(n) time, O(1) space.
- The inner skip loops need `left < right` too. Without it, `".,!"` raises IndexError,
  and a right pointer below 0 silently reads from the end (`s[-1]` is valid Python).
- `ch.isalnum()` = letter or digit. `s[::-1]` = reversed string.

## Practice: LC 167 Two Sum II (`two_sum_ii.py`)
- Sorted input + pair with a target sum -> two pointers from both ends.
- sum == target: return `[left + 1, right + 1]` (1-indexed).
- sum > target: `numbers[right]` is too big even with the smallest partner left,
  so no pair can use it. Move right inward.
- sum < target: `numbers[left]` is too small even with the biggest partner left,
  so no pair can use it. Move left inward.
- Every move discards a number that can't be in the answer, so one pass is enough.
- O(n) time, O(1) space. Session 1's hashmap version is O(n) space, not allowed here.
- Solved alone in about 10 minutes.

## Self-check questions
1. When does two pointers beat a hashmap, and what does it need from the input?
2. What breaks in Valid Palindrome if the inner loops drop the `left < right` check?
3. In Two Sum II, why can you discard `numbers[left]` when the sum is too small?
4. Why does Two Sum II return `left + 1` and `right + 1`?
5. Could Two Sum II's two-pointer approach work on unsorted input? Why not?
