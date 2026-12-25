"""LeetCode 3099: Harshad Number (Easy)
https://leetcode.com/problems/harshad-number
"""


# Copy this class to LeetCode.
class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x):
        digit_sum = 0
        rest = x
        while rest > 0:
            digit_sum += rest % 10
            rest //= 10
        if x % digit_sum == 0:
            return digit_sum
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.sumOfTheDigitsOfHarshadNumber(18) == 9
    assert s.sumOfTheDigitsOfHarshadNumber(23) == -1
    assert s.sumOfTheDigitsOfHarshadNumber(7) == 7
    print("All tests passed")
