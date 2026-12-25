"""LeetCode 2413: Smallest Even Multiple (Easy)
https://leetcode.com/problems/smallest-even-multiple
"""


# Copy this class to LeetCode.
class Solution:
    def smallestEvenMultiple(self, n):
        remainder = n % 2
        if remainder == 0:
            return n
        return n * 2


if __name__ == "__main__":
    s = Solution()
    assert s.smallestEvenMultiple(5) == 10
    assert s.smallestEvenMultiple(6) == 6
    assert s.smallestEvenMultiple(1) == 2
    print("All tests passed")
