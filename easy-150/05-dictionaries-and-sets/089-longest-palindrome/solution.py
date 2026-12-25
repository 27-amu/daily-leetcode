"""LeetCode 409: Longest Palindrome (Easy)
https://leetcode.com/problems/longest-palindrome
"""


# Copy this class to LeetCode.
class Solution:
    def longestPalindrome(self, s):
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        length = 0
        for ch in count:
            length += count[ch] // 2 * 2
        if length < len(s):
            length += 1
        return length


if __name__ == "__main__":
    s = Solution()
    assert s.longestPalindrome("abccccdd") == 7
    assert s.longestPalindrome("a") == 1
    assert s.longestPalindrome("bb") == 2
    print("All tests passed")
