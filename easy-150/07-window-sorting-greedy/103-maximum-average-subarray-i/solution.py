"""LeetCode 643: Maximum Average Subarray I (Easy)
https://leetcode.com/problems/maximum-average-subarray-i
"""


# Copy this class to LeetCode.
class Solution:
    def findMaxAverage(self, nums, k):
        window = sum(nums[:k])
        best = window
        for i in range(k, len(nums)):
            window += nums[i] - nums[i - k]
            best = max(best, window)
        return best / k


if __name__ == "__main__":
    s = Solution()
    assert s.findMaxAverage([1, 12, -5, -6, 50, 3], 4) == 12.75
    assert s.findMaxAverage([5], 1) == 5.0
    assert s.findMaxAverage([-1, -2], 1) == -1.0
    print("All tests passed")
