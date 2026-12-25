"""LeetCode 338: Counting Bits (Easy)
https://leetcode.com/problems/counting-bits
"""


# Copy this class to LeetCode.
class Solution:
    def countBits(self, n):
        bits = [0] * (n + 1)
        for i in range(1, n + 1):
            bits[i] = bits[i // 2] + i % 2
        return bits


if __name__ == "__main__":
    s = Solution()
    assert s.countBits(2) == [0, 1, 1]
    assert s.countBits(5) == [0, 1, 1, 2, 1, 2]
    assert s.countBits(0) == [0]
    print("All tests passed")
