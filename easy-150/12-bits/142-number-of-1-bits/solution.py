"""LeetCode 191: Number of 1 Bits (Easy)
https://leetcode.com/problems/number-of-1-bits
"""


# Copy this class to LeetCode.
class Solution:
    def hammingWeight(self, n):
        count = 0
        while n > 0:
            count += n % 2
            n = n // 2
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.hammingWeight(11) == 3
    assert s.hammingWeight(128) == 1
    assert s.hammingWeight(2147483645) == 30
    print("All tests passed")
