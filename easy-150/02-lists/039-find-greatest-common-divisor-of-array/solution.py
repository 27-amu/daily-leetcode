"""LeetCode 1979: Find Greatest Common Divisor of Array (Easy)
https://leetcode.com/problems/find-greatest-common-divisor-of-array
"""


# Copy this class to LeetCode.
class Solution:
    def findGCD(self, nums):
        a = max(nums)
        b = min(nums)
        while b > 0:
            a, b = b, a % b
        return a


if __name__ == "__main__":
    s = Solution()
    assert s.findGCD([2, 5, 6, 9, 10]) == 2
    assert s.findGCD([7, 5, 6, 8, 3]) == 1
    assert s.findGCD([3, 3]) == 3
    print("All tests passed")
