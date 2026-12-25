"""LeetCode 3190: Find Minimum Operations to Make All Elements Divisible by Three (Easy)
https://leetcode.com/problems/find-minimum-operations-to-make-all-elements-divisible-by-three
"""


# Copy this class to LeetCode.
class Solution:
    def minimumOperations(self, nums):
        steps = 0
        for i in range(len(nums)):
            if nums[i] % 3 != 0:
                steps += 1
        return steps


if __name__ == "__main__":
    s = Solution()
    assert s.minimumOperations([1, 2, 3, 4]) == 3
    assert s.minimumOperations([3, 6, 9]) == 0
    print("All tests passed")
