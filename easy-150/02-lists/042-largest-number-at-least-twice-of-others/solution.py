"""LeetCode 747: Largest Number At Least Twice of Others (Easy)
https://leetcode.com/problems/largest-number-at-least-twice-of-others
"""


# Copy this class to LeetCode.
class Solution:
    def dominantIndex(self, nums):
        first = -1
        second = -1
        place = -1
        for i in range(len(nums)):
            if nums[i] > first:
                second = first
                first = nums[i]
                place = i
            elif nums[i] > second:
                second = nums[i]
        if first >= 2 * second:
            return place
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.dominantIndex([3, 6, 1, 0]) == 1
    assert s.dominantIndex([1, 2, 3, 4]) == -1
    assert s.dominantIndex([0, 0, 3, 2]) == -1
    print("All tests passed")
