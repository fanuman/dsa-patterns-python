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

---

# Session 4: Two pointers (sort first, move the limiting side)

Date: Dec 16, 2026

## Concept
- Reduce a new problem to one you've solved: 3Sum = fix one number + Two Sum II.
- If only values matter (not original indices), sort first so two pointers can work.
  Sorting is O(n log n), usually smaller than the rest of the algorithm.
- Sorting puts equal values next to each other, so skipping duplicates is an O(1) check.

## Worked example: LC 15 3Sum (`three_sum.py`)
- Sort, then for each i fix nums[i] and run Two Sum II on the right side for -nums[i].
- Skip duplicates: skip i when nums[i] == nums[i - 1]; after a match, move left past copies.
  Without the i-skip, [-1, 0, 1, 2, -1, -4] returns [-1, 0, 1] twice.
- Stop early once nums[i] > 0: everything after it is positive.
- Brute force O(n^3) -> O(n^2) time. Space O(n): `sorted()` makes a copy
  (`nums.sort()` would change the caller's list).

## Practice: LC 11 Container With Most Water (`container_with_most_water.py`)
- Water = min(height[left], height[right]) * (right - left). Start at both ends.
- Always move the shorter line: it sets the water level, and any other container
  using it would be narrower and no taller, so it has already given its best answer.
- Equal heights: moving either side is safe.
- O(n) time (each step moves one pointer inward), O(1) space.
- Best container isn't always the widest: [1, 2, 100, 100, 2, 1] -> 100.
- Solved alone in about 20 minutes.

## Techniques learned
- Stress test: compare the fast solution with a brute-force one on many random inputs
  (2,000 random cases, 0 mismatches).
- Name shadowing: a variable named like its function (`max_area`) hides the function
  inside it. Use a different name such as `best`.

## Self-check questions
1. How does 3Sum turn into Two Sum II, and why does it need sorting first?
2. Where are the two duplicate checks in 3Sum, and what does each one prevent?
3. In Container With Most Water, why is it safe to discard the shorter line?
4. Why is 3Sum O(n^2) and not O(n^2 + n log n)?
5. What is a stress test, and when is it worth writing one?
