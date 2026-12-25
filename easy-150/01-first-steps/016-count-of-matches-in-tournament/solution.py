"""LeetCode 1688: Count of Matches in Tournament (Easy)
https://leetcode.com/problems/count-of-matches-in-tournament
"""


# Copy this class to LeetCode.
class Solution:
    def numberOfMatches(self, n):
        played = 0
        while n > 1:
            matches = n // 2
            n = n - matches
            played += matches
        return played


if __name__ == "__main__":
    s = Solution()
    assert s.numberOfMatches(7) == 6
    assert s.numberOfMatches(14) == 13
    assert s.numberOfMatches(1) == 0
    print("All tests passed")
