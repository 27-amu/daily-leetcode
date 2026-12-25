"""LeetCode 1480: Running Sum of 1d Array (Easy)
https://leetcode.com/problems/running-sum-of-1d-array
"""


# Copy this class to LeetCode.
class Solution:
    def runningSum(self, nums):
        total = 0
        answer = []
        for i in range(len(nums)):
            total += nums[i]
            answer.append(total)
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.runningSum([1, 2, 3, 4]) == [1, 3, 6, 10]
    assert s.runningSum([1, 1, 1, 1, 1]) == [1, 2, 3, 4, 5]
    print("All tests passed")
