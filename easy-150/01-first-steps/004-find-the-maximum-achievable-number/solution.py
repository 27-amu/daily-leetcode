"""LeetCode 2769: Find the Maximum Achievable Number (Easy)
https://leetcode.com/problems/find-the-maximum-achievable-number
"""


# Copy this class to LeetCode.
class Solution:
    def theMaximumAchievableX(self, num, t):
        gap = 2 * t
        return num + gap


if __name__ == "__main__":
    s = Solution()
    assert s.theMaximumAchievableX(4, 3) == 10
    assert s.theMaximumAchievableX(4, 1) == 6
    assert s.theMaximumAchievableX(1, 5) == 11
    print("All tests passed")
