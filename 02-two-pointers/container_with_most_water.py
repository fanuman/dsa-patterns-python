"""LC 11 Container With Most Water (Medium). Pattern: Two pointers (opposite ends).

Given a list height where height[i] is the height of a vertical line at
position i, choose two lines that, with the floor, hold the most water.
Water held = min(height[left], height[right]) * (right - left).
Return the maximum water.

Example: [1, 8, 6, 2, 5, 4, 8, 3, 7] -> 49  (lines at 1 and 8: min(8, 7) * 7)
Example: [1, 1] -> 1
"""


def max_area(height: list[int]) -> int:
    left, right, maximum_area = 0, len(height) - 1, 0

    while left < right:
        area = min(height[left], height[right]) * (right - left)

        if area > maximum_area:
            maximum_area = area

        if height[left] > height[right]:
            right -=1
        else:
            left += 1

    return maximum_area


if __name__ == "__main__":
    cases = [
        ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),
        ([1,1], 1),
        ([7,8], 7),
        ([5,5,5,5], 15),
        ([1, 2, 100, 100, 2, 1], 100)
    ]
    for height, expected in cases:
        assert max_area(height) == expected, height
    print("All tests passed")