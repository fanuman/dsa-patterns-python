"""LC 15 3Sum (Medium). Pattern: Two pointers (sort, fix one, Two Sum II on the rest).

Given a list nums, return all unique triplets [a, b, c] of values from three
different positions where a + b + c == 0. The result must not contain
duplicate triplets. Order doesn't matter.

Example: [-1, 0, 1, 2, -1, -4] -> [[-1, -1, 2], [-1, 0, 1]]
Example: [0, 1, 1] -> []
"""


def three_sum_brute(nums: list[int]) -> list[list[int]]:
    """Try every triplet; a set of sorted tuples removes duplicates. Time O(n^3)."""
    found = set()
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] + nums[j] + nums[k] == 0:
                    found.add(tuple(sorted((nums[i], nums[j], nums[k]))))
    return [list(t) for t in found]


def three_sum(nums: list[int]) -> list[list[int]]:
    """Sort, fix nums[i], two pointers on the rest. Time O(n^2), space O(n)."""
    nums = sorted(nums)  # a sorted copy, so the caller's list isn't changed
    result = []
    for i in range(len(nums) - 2):
        if nums[i] > 0:  # everything after is positive too: no sum of 0 left
            break
        if i > 0 and nums[i] == nums[i - 1]:  # same first number = same triplets
            continue
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:  # skip copies
                    left += 1
    return result


def normalize(triplets: list[list[int]]) -> list[list[int]]:
    """Sort inside each triplet, then sort the list, so order doesn't matter."""
    return sorted(sorted(t) for t in triplets)


if __name__ == "__main__":
    cases = [
        ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),  # basic, with a repeated -1
        ([0, 1, 1], []),                                     # no triplet sums to 0
        ([0, 0, 0], [[0, 0, 0]]),                            # all zeros
        ([0, 0, 0, 0], [[0, 0, 0]]),                         # extra zero must not repeat the triplet
        ([-2, 0, 0, 2, 2], [[-2, 0, 2]]),                    # copies on both pointer sides
        ([], []),                                            # empty input
        ([1, 2, -2, -1], []),                                # only pairs cancel, no triplet
    ]
    for nums, expected in cases:
        assert normalize(three_sum_brute(nums)) == normalize(expected), nums
        assert normalize(three_sum(nums)) == normalize(expected), nums
    print("All tests passed")
