"""LeetCode 561: Array Partition (Easy)
https://leetcode.com/problems/array-partition
"""


# Copy this class to LeetCode.
class Solution:
    def arrayPairSum(self, nums):
        nums.sort()
        total = 0
        for i in range(0, len(nums), 2):
            total += nums[i]
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.arrayPairSum([1, 4, 3, 2]) == 4
    assert s.arrayPairSum([6, 2, 6, 5, 1, 2]) == 9
    print("All tests passed")
