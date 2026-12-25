"""LeetCode 344: Reverse String (Easy)
https://leetcode.com/problems/reverse-string
"""


# Copy this class to LeetCode.
class Solution:
    def reverseString(self, s):
        left = 0
        right = len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1


if __name__ == "__main__":
    s = Solution()
    letters = ["h", "e", "l", "l", "o"]
    s.reverseString(letters)
    assert letters == ["o", "l", "l", "e", "h"]
    print("All tests passed")
