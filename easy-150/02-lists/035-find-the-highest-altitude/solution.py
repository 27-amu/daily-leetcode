"""LeetCode 1732: Find the Highest Altitude (Easy)
https://leetcode.com/problems/find-the-highest-altitude
"""


# Copy this class to LeetCode.
class Solution:
    def largestAltitude(self, gain):
        height = 0
        highest = 0
        for i in range(len(gain)):
            height += gain[i]
            highest = max(highest, height)
        return highest


if __name__ == "__main__":
    s = Solution()
    assert s.largestAltitude([-5, 1, 5, 0, -7]) == 1
    assert s.largestAltitude([-4, -3, -2, -1, 4, 3, 2]) == 0
    print("All tests passed")
