"""LeetCode 268: Missing Number (Easy)
https://leetcode.com/problems/missing-number
"""


# Copy this class to LeetCode.
class Solution:
    def missingNumber(self, nums):
        n = len(nums)
        expected = n * (n + 1) // 2
        real = sum(nums)
        return expected - real


if __name__ == "__main__":
    s = Solution()
    assert s.missingNumber([3, 0, 1]) == 2
    assert s.missingNumber([0, 1]) == 2
    assert s.missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    print("All tests passed")
