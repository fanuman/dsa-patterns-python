# DSA Patterns in Python

An 8-week, pattern-based plan to prepare for coding interview rounds
for AI Engineer roles. Each weekday I learn one problem-solving pattern
and solve a practice problem myself. Each Saturday I do a timed mock
interview and a practical Python task.

## How each session works

1. **Concept:** what the pattern is and the signals that point to it.
2. **Worked example:** brute force first, then the optimized solution,
   with time and space complexity.
3. **Practice:** I solve a similar problem on my own. Hints come one at
   a time; the solution only if I'm still stuck.
4. **Review:** correctness, edge cases and complexity.

## Repo layout

    01-hashmap/
      notes.md            concept, signals, walkthrough, self-check questions
      two_sum.py          worked example, with tests
      valid_anagram.py    my practice solution, with tests
    02-two-pointers/
    ...
    mocks/week-01.md      Saturday mock: problems, time taken, feedback
    python-tasks/week-01-word-count/   practical Python task

Every solution file ends with `assert` tests, so it can be checked with:

    python 01-hashmap/two_sum.py

## Patterns

| Week | Patterns |
|------|----------|
| 1 | Hashmap, Two pointers, Sliding window |
| 2 | Sliding window, Prefix sum, Stack, Monotonic stack |
| 3 | Monotonic stack, Binary search, Linked list |
| 4 | Tree DFS, Tree BFS, Graphs |
| 5 | Graphs (incl. topological sort), Heap, Intervals |
| 6 | Intervals, Matrix, Backtracking |
| 7 | Greedy, Dynamic programming |
| 8 | Union Find, Trie, Bit manipulation (optional), revision, final mock |
