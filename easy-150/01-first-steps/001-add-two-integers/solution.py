"""LeetCode 2235: Add Two Integers (Easy)
https://leetcode.com/problems/add-two-integers
"""


# Copy this class to LeetCode.
class Solution:
    def sum(self, num1, num2):
        total = num1 + num2
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.sum(12, 5) == 17
    assert s.sum(-10, 4) == -6
    assert s.sum(0, 0) == 0
    print("All tests passed")
