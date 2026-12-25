"""LeetCode 1518: Water Bottles (Easy)
https://leetcode.com/problems/water-bottles
"""


# Copy this class to LeetCode.
class Solution:
    def numWaterBottles(self, numBottles, numExchange):
        drunk = numBottles
        empty = numBottles
        while empty >= numExchange:
            new = empty // numExchange
            left = empty % numExchange
            drunk += new
            empty = new + left
        return drunk


if __name__ == "__main__":
    s = Solution()
    assert s.numWaterBottles(9, 3) == 13
    assert s.numWaterBottles(15, 4) == 19
    assert s.numWaterBottles(2, 3) == 2
    print("All tests passed")
