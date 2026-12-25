"""LeetCode 2520: Count the Digits That Divide a Number (Easy)
https://leetcode.com/problems/count-the-digits-that-divide-a-number
"""


# Copy this class to LeetCode.
class Solution:
    def countDigits(self, num):
        count = 0
        rest = num
        while rest > 0:
            digit = rest % 10
            if num % digit == 0:
                count += 1
            rest //= 10
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.countDigits(7) == 1
    assert s.countDigits(121) == 2
    assert s.countDigits(1248) == 4
    print("All tests passed")
