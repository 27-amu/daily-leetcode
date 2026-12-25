"""LeetCode 1221: Split a String in Balanced Strings (Easy)
https://leetcode.com/problems/split-a-string-in-balanced-strings
"""


# Copy this class to LeetCode.
class Solution:
    def balancedStringSplit(self, s):
        balance = 0
        pieces = 0
        for i in range(len(s)):
            if s[i] == "L":
                balance += 1
            else:
                balance -= 1
            if balance == 0:
                pieces += 1
        return pieces


if __name__ == "__main__":
    s = Solution()
    assert s.balancedStringSplit("RLRRLLRLRL") == 4
    assert s.balancedStringSplit("RLRRRLLRLL") == 2
    assert s.balancedStringSplit("LLLLRRRR") == 1
    print("All tests passed")
