"""LeetCode 2108: Find First Palindromic String in the Array (Easy)
https://leetcode.com/problems/find-first-palindromic-string-in-the-array
"""


# Copy this class to LeetCode.
class Solution:
    def firstPalindrome(self, words):
        for word in words:
            if word == word[::-1]:
                return word
        return ""


if __name__ == "__main__":
    s = Solution()
    assert s.firstPalindrome(["abc", "car", "ada", "racecar", "cool"]) == "ada"
    assert s.firstPalindrome(["def", "ghi"]) == ""
    print("All tests passed")
