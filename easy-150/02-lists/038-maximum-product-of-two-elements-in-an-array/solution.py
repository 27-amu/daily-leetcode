"""LeetCode 1464: Maximum Product of Two Elements in an Array (Easy)
https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array
"""


# Copy this class to LeetCode.
class Solution:
    def maxProduct(self, nums):
        first = 0
        second = 0
        for i in range(len(nums)):
            x = nums[i]
            if x > first:
                second = first
                first = x
            elif x > second:
                second = x
        return (first - 1) * (second - 1)


if __name__ == "__main__":
    s = Solution()
    assert s.maxProduct([3, 4, 5, 2]) == 12
    assert s.maxProduct([1, 5, 4, 5]) == 16
    assert s.maxProduct([3, 7]) == 12
    print("All tests passed")
