"""LeetCode 69: Sqrt(x) (Easy)
https://leetcode.com/problems/sqrtx
"""


# Copy this class to LeetCode.
class Solution:
    def mySqrt(self, x):
        left = 0
        right = x
        answer = 0
        while left <= right:
            mid = (left + right) // 2
            if mid * mid <= x:
                answer = mid
                left = mid + 1
            else:
                right = mid - 1
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.mySqrt(4) == 2
    assert s.mySqrt(8) == 2
    assert s.mySqrt(0) == 0
    assert s.mySqrt(1) == 1
    assert s.mySqrt(99) == 9
    print("All tests passed")
