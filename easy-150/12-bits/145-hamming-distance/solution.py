"""LeetCode 461: Hamming Distance (Easy)
https://leetcode.com/problems/hamming-distance
"""


# Copy this class to LeetCode.
class Solution:
    def hammingDistance(self, x, y):
        different = x ^ y
        count = 0
        while different > 0:
            count += different % 2
            different //= 2
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.hammingDistance(1, 4) == 2
    assert s.hammingDistance(3, 1) == 1
    assert s.hammingDistance(7, 7) == 0
    print("All tests passed")
