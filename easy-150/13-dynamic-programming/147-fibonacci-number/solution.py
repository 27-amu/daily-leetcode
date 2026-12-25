"""LeetCode 509: Fibonacci Number (Easy)
https://leetcode.com/problems/fibonacci-number
"""


# Copy this class to LeetCode.
class Solution:
    def fib(self, n):
        if n < 2:
            return n
        before = 0
        now = 1
        for i in range(2, n + 1):
            before, now = now, before + now
        return now


if __name__ == "__main__":
    s = Solution()
    assert s.fib(0) == 0
    assert s.fib(2) == 1
    assert s.fib(4) == 3
    assert s.fib(10) == 55
    print("All tests passed")
