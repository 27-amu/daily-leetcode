"""LeetCode 1716: Calculate Money in Leetcode Bank (Easy)
https://leetcode.com/problems/calculate-money-in-leetcode-bank
"""


# Copy this class to LeetCode.
class Solution:
    def totalMoney(self, n):
        total = 0
        for day in range(n):
            weeks = day // 7
            weekday = day % 7
            money = 1 + weeks + weekday
            total += money
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.totalMoney(4) == 10
    assert s.totalMoney(10) == 37
    assert s.totalMoney(9) == 33
    assert s.totalMoney(20) == 96
    print("All tests passed")
