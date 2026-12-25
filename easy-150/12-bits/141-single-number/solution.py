"""LeetCode 136: Single Number (Easy)
https://leetcode.com/problems/single-number
"""


# Copy this class to LeetCode.
class Solution:
    def singleNumber(self, nums):
        result = 0
        for i in range(len(nums)):
            result = result ^ nums[i]
        return result


if __name__ == "__main__":
    s = Solution()
    assert s.singleNumber([2, 2, 1]) == 1
    assert s.singleNumber([4, 1, 2, 1, 2]) == 4
    assert s.singleNumber([1]) == 1
    print("All tests passed")
