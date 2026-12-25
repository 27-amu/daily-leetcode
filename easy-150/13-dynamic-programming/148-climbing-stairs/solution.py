"""LeetCode 70: Climbing Stairs (Easy)
https://leetcode.com/problems/climbing-stairs
"""


# Copy this class to LeetCode.
class Solution:
    def climbStairs(self, n):
        ways = [0, 1, 2]
        for i in range(3, n + 1):
            ways.append(ways[i - 1] + ways[i - 2])
        return ways[n]


if __name__ == "__main__":
    s = Solution()
    assert s.climbStairs(2) == 2
    assert s.climbStairs(3) == 3
    assert s.climbStairs(1) == 1
    assert s.climbStairs(5) == 8
    print("All tests passed")
