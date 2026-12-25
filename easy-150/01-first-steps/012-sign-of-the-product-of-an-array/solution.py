"""LeetCode 1822: Sign of the Product of an Array (Easy)
https://leetcode.com/problems/sign-of-the-product-of-an-array
"""


# Copy this class to LeetCode.
class Solution:
    def arraySign(self, nums):
        sign = 1
        for x in nums:
            if x == 0:
                return 0
            if x < 0:
                sign = -sign
        return sign


if __name__ == "__main__":
    s = Solution()
    assert s.arraySign([-1, 4, -3, -2]) == -1
    assert s.arraySign([1, 5, 0, 2, -3]) == 0
    assert s.arraySign([-1, 1, -1, 1, -1]) == -1
    assert s.arraySign([-2, -3]) == 1
    print("All tests passed")
