"""LeetCode 2651: Calculate Delayed Arrival Time (Easy)
https://leetcode.com/problems/calculate-delayed-arrival-time
"""


# Copy this class to LeetCode.
class Solution:
    def findDelayedArrivalTime(self, arrivalTime, delayedTime):
        hour = arrivalTime + delayedTime
        return hour % 24


if __name__ == "__main__":
    s = Solution()
    assert s.findDelayedArrivalTime(15, 5) == 20
    assert s.findDelayedArrivalTime(13, 11) == 0
    assert s.findDelayedArrivalTime(21, 5) == 2
    print("All tests passed")
