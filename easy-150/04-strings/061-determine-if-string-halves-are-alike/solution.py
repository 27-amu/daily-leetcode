"""LeetCode 1704: Determine if String Halves Are Alike (Easy)
https://leetcode.com/problems/determine-if-string-halves-are-alike
"""


# Copy this class to LeetCode.
class Solution:
    def halvesAreAlike(self, s):
        half = len(s) // 2
        difference = 0
        for i in range(len(s)):
            if s[i] in "aeiouAEIOU":
                if i < half:
                    difference += 1
                else:
                    difference -= 1
        return difference == 0


if __name__ == "__main__":
    s = Solution()
    assert s.halvesAreAlike("book") is True
    assert s.halvesAreAlike("textbook") is False
    assert s.halvesAreAlike("AbCd") is False
    print("All tests passed")
