"""LeetCode 374: Guess Number Higher or Lower (Easy)
https://leetcode.com/problems/guess-number-higher-or-lower
"""


PICKED = 6


def guess(num):
    """LeetCode gives you this function. This is a small copy for testing."""
    if num == PICKED:
        return 0
    return 1 if num < PICKED else -1


# Copy this class to LeetCode.
class Solution:
    def guessNumber(self, n):
        left = 1
        right = n
        while left <= right:
            mid = (left + right) // 2
            result = guess(mid)
            if result == 0:
                return mid
            if result == 1:
                left = mid + 1
            else:
                right = mid - 1


if __name__ == "__main__":
    s = Solution()
    assert s.guessNumber(10) == 6
    assert s.guessNumber(6) == 6
    assert s.guessNumber(1000) == 6
    print("All tests passed")
