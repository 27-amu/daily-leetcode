"""LeetCode 485: Max Consecutive Ones (Easy)
https://leetcode.com/problems/max-consecutive-ones
"""


# Copy this class to LeetCode.
class Solution:
    def findMaxConsecutiveOnes(self, nums):
        streak = 0
        best = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                streak += 1
            else:
                streak = 0
            best = max(best, streak)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.findMaxConsecutiveOnes([1, 1, 0, 1, 1, 1]) == 3
    assert s.findMaxConsecutiveOnes([1, 0, 1, 1, 0, 1]) == 2
    assert s.findMaxConsecutiveOnes([0, 0]) == 0
    print("All tests passed")
