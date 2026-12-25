"""LeetCode 2073: Time Needed to Buy Tickets (Easy)
https://leetcode.com/problems/time-needed-to-buy-tickets
"""


# Copy this class to LeetCode.
class Solution:
    def timeRequiredToBuy(self, tickets, k):
        need = tickets[k]
        seconds = 0
        for i in range(len(tickets)):
            if i <= k:
                buys = min(tickets[i], need)
            else:
                buys = min(tickets[i], need - 1)
            seconds += buys
        return seconds


if __name__ == "__main__":
    s = Solution()
    assert s.timeRequiredToBuy([2, 3, 2], 2) == 6
    assert s.timeRequiredToBuy([5, 1, 1, 1], 0) == 8
    print("All tests passed")
