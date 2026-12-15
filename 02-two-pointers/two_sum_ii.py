"""LC 167 Two Sum II - Input Array Is Sorted (Medium). Pattern: Two pointers.

Given numbers sorted in ascending order and a target, return the 1-indexed
positions [index1, index2] of the two numbers that add up to target, with
index1 < index2. Exactly one solution exists; the same element can't be used
twice. Use only O(1) extra space.

Example: numbers = [2, 7, 11, 15], target = 9 -> [1, 2]
Example: numbers = [2, 3, 4], target = 6 -> [1, 3]
"""


def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    left, right = 0, len(numbers) - 1

    while left < right:
        num_sum = numbers[left] + numbers[right]
        if num_sum == target:
            return [left+1, right+1]
        elif num_sum < target:
            left += 1
        else:
            right -=1

    return []


if __name__ == "__main__":
    cases = [
        ([2, 7, 11, 15], 9, [1, 2]),
        ([2, 3, 4], 6, [1, 3]),
        ([-1, 0], -1, [1,2]),
        ([1, 2, 10, 18], 12, [2,3]),
        ([3, 3], 6, [1, 2])
    ]
    for numbers, target, expected in cases:
        assert two_sum_sorted(numbers, target) == expected, (numbers, target)
    print("All tests passed")