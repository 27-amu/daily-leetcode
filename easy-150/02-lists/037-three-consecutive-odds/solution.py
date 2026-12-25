"""LeetCode 1550: Three Consecutive Odds (Easy)
https://leetcode.com/problems/three-consecutive-odds
"""


# Copy this class to LeetCode.
class Solution:
    def threeConsecutiveOdds(self, arr):
        streak = 0
        for i in range(len(arr)):
            if arr[i] % 2 == 1:
                streak += 1
            else:
                streak = 0
            if streak == 3:
                return True
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.threeConsecutiveOdds([2, 6, 4, 1]) is False
    assert s.threeConsecutiveOdds([1, 2, 34, 3, 4, 5, 7, 23, 12]) is True
    assert s.threeConsecutiveOdds([1, 1]) is False
    print("All tests passed")
