"""LeetCode 392: Is Subsequence (Easy)
https://leetcode.com/problems/is-subsequence
"""


# Copy this class to LeetCode.
class Solution:
    def isSubsequence(self, s, t):
        i = 0
        for j in range(len(t)):
            if i < len(s) and s[i] == t[j]:
                i += 1
        return i == len(s)


if __name__ == "__main__":
    s = Solution()
    assert s.isSubsequence("abc", "ahbgdc") is True
    assert s.isSubsequence("axc", "ahbgdc") is False
    assert s.isSubsequence("", "abc") is True
    print("All tests passed")
