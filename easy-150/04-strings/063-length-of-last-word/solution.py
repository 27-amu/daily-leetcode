"""LeetCode 58: Length of Last Word (Easy)
https://leetcode.com/problems/length-of-last-word
"""


# Copy this class to LeetCode.
class Solution:
    def lengthOfLastWord(self, s):
        i = len(s) - 1
        while s[i] == " ":
            i -= 1
        length = 0
        while i >= 0 and s[i] != " ":
            length += 1
            i -= 1
        return length


if __name__ == "__main__":
    s = Solution()
    assert s.lengthOfLastWord("Hello World") == 5
    assert s.lengthOfLastWord("   fly me   to   the moon  ") == 4
    assert s.lengthOfLastWord("a") == 1
    print("All tests passed")
