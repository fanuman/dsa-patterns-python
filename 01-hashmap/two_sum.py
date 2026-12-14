"""LC 1 Two Sum (Easy). Pattern: Hashmap / counting.

Given nums and target, return the indices of the two numbers that add up
to target. Exactly one solution exists; the same element can't be used twice.

Example: nums = [2, 7, 11, 15], target = 9 -> [0, 1]
"""


def two_sum_brute(nums: list[int], target: int) -> list[int]:
    """Check every pair. Time O(n^2), space O(1)."""
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []


def two_sum(nums: list[int], target: int) -> list[int]:
    """One pass with a hashmap of value -> index. Time O(n), space O(n)."""
    seen = {}  # value -> index where we saw it
    for i, x in enumerate(nums):
        need = target - x  # the partner x needs
        if need in seen:  # check BEFORE storing x, so x can't pair with itself
            return [seen[need], i]
        seen[x] = i
    return []


if __name__ == "__main__":
    cases = [
        ([2, 7, 11, 15], 9, [0, 1]),          # basic
        ([3, 2, 4], 6, [1, 2]),               # 3 must not pair with itself
        ([3, 3], 6, [0, 1]),                  # duplicates
        ([-1, -2, -3, -4, -5], -8, [2, 4]),   # negatives
    ]
    for nums, target, expected in cases:
        assert two_sum_brute(nums, target) == expected
        assert two_sum(nums, target) == expected
    print("All tests passed")
