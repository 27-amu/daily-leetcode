"""LeetCode 121: Best Time to Buy and Sell Stock (Easy)
https://leetcode.com/problems/best-time-to-buy-and-sell-stock
"""


# Copy this class to LeetCode.
class Solution:
    def maxProfit(self, prices):
        cheapest = prices[0]
        best = 0
        for i in range(1, len(prices)):
            if prices[i] < cheapest:
                cheapest = prices[i]
            else:
                best = max(best, prices[i] - cheapest)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxProfit([7, 1, 5, 3, 6, 4]) == 5
    assert s.maxProfit([7, 6, 4, 3, 1]) == 0
    assert s.maxProfit([2, 4, 1]) == 2
    print("All tests passed")
