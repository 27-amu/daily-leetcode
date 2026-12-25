"""LeetCode 231: Power of Two (Easy)
https://leetcode.com/problems/power-of-two
"""


# Copy this class to LeetCode.
class Solution:
    def isPowerOfTwo(self, n):
        if n <= 0:
            return False
        return n & (n - 1) == 0


if __name__ == "__main__":
    s = Solution()
    assert s.isPowerOfTwo(1) is True
    assert s.isPowerOfTwo(16) is True
    assert s.isPowerOfTwo(3) is False
    assert s.isPowerOfTwo(0) is False
    print("All tests passed")
