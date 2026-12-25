"""LeetCode 2427: Number of Common Factors (Easy)
https://leetcode.com/problems/number-of-common-factors
"""


# Copy this class to LeetCode.
class Solution:
    def commonFactors(self, a, b):
        count = 0
        for x in range(1, min(a, b) + 1):
            if a % x == 0 and b % x == 0:
                count += 1
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.commonFactors(12, 6) == 4
    assert s.commonFactors(25, 30) == 2
    assert s.commonFactors(1, 1) == 1
    print("All tests passed")
