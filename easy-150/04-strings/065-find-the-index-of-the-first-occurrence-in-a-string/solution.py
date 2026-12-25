"""LeetCode 28: Find the Index of the First Occurrence in a String (Easy)
https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string
"""


# Copy this class to LeetCode.
class Solution:
    def strStr(self, haystack, needle):
        size = len(needle)
        for i in range(len(haystack) - size + 1):
            piece = haystack[i : i + size]
            if piece == needle:
                return i
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.strStr("sadbutsad", "sad") == 0
    assert s.strStr("leetcode", "leeto") == -1
    assert s.strStr("hello", "ll") == 2
    assert s.strStr("a", "a") == 0
    print("All tests passed")
