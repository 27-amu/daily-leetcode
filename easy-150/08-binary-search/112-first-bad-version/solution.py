"""LeetCode 278: First Bad Version (Easy)
https://leetcode.com/problems/first-bad-version
"""


FIRST_BAD = 6


def isBadVersion(version):
    """LeetCode gives you this function. This is a small copy for testing."""
    return version >= FIRST_BAD


# Copy this class to LeetCode.
class Solution:
    def firstBadVersion(self, n):
        left = 1
        right = n
        while left < right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left


if __name__ == "__main__":
    s = Solution()
    assert s.firstBadVersion(8) == 6
    assert s.firstBadVersion(6) == 6
    assert s.firstBadVersion(100) == 6
    print("All tests passed")
