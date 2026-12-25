"""LeetCode 1342: Number of Steps to Reduce a Number to Zero (Easy)
https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero
"""


# Copy this class to LeetCode.
class Solution:
    def numberOfSteps(self, num):
        steps = 0
        while num > 0:
            old = num
            if num % 2 == 0:
                num //= 2
            else:
                num -= 1
            steps += 1
        return steps


if __name__ == "__main__":
    s = Solution()
    assert s.numberOfSteps(14) == 6
    assert s.numberOfSteps(8) == 4
    assert s.numberOfSteps(0) == 0
    print("All tests passed")
