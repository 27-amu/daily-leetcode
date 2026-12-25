"""LeetCode 1446: Consecutive Characters (Easy)
https://leetcode.com/problems/consecutive-characters
"""


# Copy this class to LeetCode.
class Solution:
    def maxPower(self, s):
        streak = 1
        best = 1
        for i in range(1, len(s)):
            if s[i] == s[i - 1]:
                streak += 1
            else:
                streak = 1
            best = max(best, streak)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxPower("leetcode") == 2
    assert s.maxPower("abbcccddddeeeeedcba") == 5
    assert s.maxPower("j") == 1
    print("All tests passed")
