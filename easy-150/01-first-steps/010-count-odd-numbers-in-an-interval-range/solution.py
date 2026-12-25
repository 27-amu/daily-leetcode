"""LeetCode 1523: Count Odd Numbers in an Interval Range (Easy)
https://leetcode.com/problems/count-odd-numbers-in-an-interval-range
"""


# Copy this class to LeetCode.
class Solution:
    def countOdds(self, low, high):
        up_to_high = (high + 1) // 2
        below_low = low // 2
        return up_to_high - below_low


if __name__ == "__main__":
    s = Solution()
    assert s.countOdds(3, 7) == 3
    assert s.countOdds(8, 10) == 1
    assert s.countOdds(1, 1) == 1
    print("All tests passed")
