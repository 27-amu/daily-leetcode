"""LeetCode 2824: Count Pairs Whose Sum is Less than Target (Easy)
https://leetcode.com/problems/count-pairs-whose-sum-is-less-than-target
"""


# Copy this class to LeetCode.
class Solution:
    def countPairs(self, nums, target):
        count = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] < target:
                    count += 1
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.countPairs([-1, 1, 2, 3, 1], 2) == 3
    assert s.countPairs([-6, 2, 5, -2, -7, -1, 3], -2) == 10
    print("All tests passed")
