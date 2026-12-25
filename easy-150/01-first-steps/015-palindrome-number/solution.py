"""LeetCode 9: Palindrome Number (Easy)
https://leetcode.com/problems/palindrome-number
"""


# Copy this class to LeetCode.
class Solution:
    def isPalindrome(self, x):
        if x < 0:
            return False
        rest = x
        reversed_num = 0
        while rest > 0:
            digit = rest % 10
            reversed_num = reversed_num * 10 + digit
            rest //= 10
        return reversed_num == x


if __name__ == "__main__":
    s = Solution()
    assert s.isPalindrome(121) is True
    assert s.isPalindrome(-121) is False
    assert s.isPalindrome(10) is False
    assert s.isPalindrome(7) is True
    print("All tests passed")
