"""LeetCode 1672: Richest Customer Wealth (Easy)
https://leetcode.com/problems/richest-customer-wealth
"""


# Copy this class to LeetCode.
class Solution:
    def maximumWealth(self, accounts):
        best = 0
        for customer in accounts:
            wealth = sum(customer)
            if wealth > best:
                best = wealth
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maximumWealth([[1, 2, 3], [3, 2, 1]]) == 6
    assert s.maximumWealth([[1, 5], [7, 3], [3, 5]]) == 10
    print("All tests passed")
