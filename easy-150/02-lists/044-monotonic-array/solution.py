"""LeetCode 896: Monotonic Array (Easy)
https://leetcode.com/problems/monotonic-array
"""


# Copy this class to LeetCode.
class Solution:
    def isMonotonic(self, nums):
        up = True
        down = True
        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                up = False
            if nums[i] > nums[i - 1]:
                down = False
        return up or down


if __name__ == "__main__":
    s = Solution()
    assert s.isMonotonic([1, 2, 2, 3]) is True
    assert s.isMonotonic([6, 5, 4, 4]) is True
    assert s.isMonotonic([1, 3, 2]) is False
    assert s.isMonotonic([5]) is True
    print("All tests passed")
