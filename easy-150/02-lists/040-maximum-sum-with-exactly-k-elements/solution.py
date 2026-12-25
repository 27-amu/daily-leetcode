"""LeetCode 2656: Maximum Sum With Exactly K Elements (Easy)
https://leetcode.com/problems/maximum-sum-with-exactly-k-elements
"""


# Copy this class to LeetCode.
class Solution:
    def maximizeSum(self, nums, k):
        biggest = max(nums)
        score = 0
        for turn in range(k):
            score += biggest
            biggest += 1
        return score


if __name__ == "__main__":
    s = Solution()
    assert s.maximizeSum([1, 2, 3, 4, 5], 3) == 18
    assert s.maximizeSum([5, 5, 5], 2) == 11
    print("All tests passed")
