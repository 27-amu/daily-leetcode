"""LeetCode 1281: Subtract the Product and Sum of Digits of an Integer (Easy)
https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer
"""


# Copy this class to LeetCode.
class Solution:
    def subtractProductAndSum(self, n):
        product = 1
        total = 0
        while n > 0:
            digit = n % 10
            product *= digit
            total += digit
            n //= 10
        return product - total


if __name__ == "__main__":
    s = Solution()
    assert s.subtractProductAndSum(234) == 15
    assert s.subtractProductAndSum(4421) == 21
    assert s.subtractProductAndSum(7) == 0
    print("All tests passed")
