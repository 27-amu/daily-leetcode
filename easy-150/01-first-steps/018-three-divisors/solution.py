"""LeetCode 1952: Three Divisors (Easy)
https://leetcode.com/problems/three-divisors
"""


# Copy this class to LeetCode.
class Solution:
    def isThree(self, n):
        count = 0
        for d in range(1, n + 1):
            if n % d == 0:
                count += 1
        return count == 3


if __name__ == "__main__":
    s = Solution()
    assert s.isThree(2) is False
    assert s.isThree(4) is True
    assert s.isThree(9) is True
    assert s.isThree(12) is False
    print("All tests passed")
