"""LeetCode 1486: XOR Operation in an Array (Easy)
https://leetcode.com/problems/xor-operation-in-an-array
"""


# Copy this class to LeetCode.
class Solution:
    def xorOperation(self, n, start):
        result = 0
        for i in range(n):
            x = start + 2 * i
            result = result ^ x
        return result


if __name__ == "__main__":
    s = Solution()
    assert s.xorOperation(5, 0) == 8
    assert s.xorOperation(4, 3) == 8
    assert s.xorOperation(1, 7) == 7
    print("All tests passed")
