"""LC 128 Longest Consecutive Sequence (Medium). Pattern: Hashmap / counting.

Given an unsorted list of integers nums, return the length of the longest
run of consecutive numbers. The solution must run in O(n) time.

Example: [100, 4, 200, 1, 3, 2] -> 4  (run: 1, 2, 3, 4)
Example: [0, 3, 7, 2, 5, 8, 4, 6, 0, 1] -> 9  (run: 0..8)
"""


def longest_consecutive(nums: list[int]) -> int:
    nums_set = set(nums)
    max_consecutive = 0

    for n in nums_set:
        if n - 1 not in nums_set:
            seq_count = 1
            next_num = n + 1
            while next_num in nums_set:
                seq_count += 1
                next_num += 1

            if seq_count > max_consecutive:
                max_consecutive = seq_count

    return max_consecutive


if __name__ == "__main__":
    cases = [
        ([100, 4, 200, 1, 3, 2], 4),   # what this case checks
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([], 0),
        ([1,2,1,3,5,4,4], 5),
    ]
    for nums, expected in cases:
        assert longest_consecutive(nums) == expected, nums
    print("All tests passed")