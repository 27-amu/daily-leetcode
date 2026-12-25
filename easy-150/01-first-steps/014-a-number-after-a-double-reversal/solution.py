"""LeetCode 2119: A Number After a Double Reversal (Easy)
https://leetcode.com/problems/a-number-after-a-double-reversal
"""


# Copy this class to LeetCode.
class Solution:
    def isSameAfterReversals(self, num):
        if num == 0:
            return True
        last_digit = num % 10
        return last_digit != 0


if __name__ == "__main__":
    s = Solution()
    assert s.isSameAfterReversals(526) is True
    assert s.isSameAfterReversals(1800) is False
    assert s.isSameAfterReversals(0) is True
    print("All tests passed")
