"""LeetCode 3110: Score of a String (Easy)
https://leetcode.com/problems/score-of-a-string
"""


# Copy this class to LeetCode.
class Solution:
    def scoreOfString(self, s):
        score = 0
        for i in range(len(s) - 1):
            a = ord(s[i])
            b = ord(s[i + 1])
            score += abs(a - b)
        return score


if __name__ == "__main__":
    s = Solution()
    assert s.scoreOfString("hello") == 13
    assert s.scoreOfString("zaz") == 50
    print("All tests passed")
