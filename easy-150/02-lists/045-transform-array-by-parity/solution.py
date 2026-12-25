"""LeetCode 3467: Transform Array by Parity (Easy)
https://leetcode.com/problems/transform-array-by-parity
"""


# Copy this class to LeetCode.
class Solution:
    def transformArray(self, nums):
        evens = 0
        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                evens += 1
        odds = len(nums) - evens
        return [0] * evens + [1] * odds


if __name__ == "__main__":
    s = Solution()
    assert s.transformArray([4, 3, 2, 1]) == [0, 0, 1, 1]
    assert s.transformArray([1, 5, 1, 4, 2]) == [0, 0, 1, 1, 1]
    print("All tests passed")
