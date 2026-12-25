"""LeetCode 766: Toeplitz Matrix (Easy)
https://leetcode.com/problems/toeplitz-matrix
"""


# Copy this class to LeetCode.
class Solution:
    def isToeplitzMatrix(self, matrix):
        for r in range(1, len(matrix)):
            for c in range(1, len(matrix[0])):
                if matrix[r][c] != matrix[r - 1][c - 1]:
                    return False
        return True


if __name__ == "__main__":
    s = Solution()
    assert s.isToeplitzMatrix([[1, 2, 3, 4], [5, 1, 2, 3], [9, 5, 1, 2]]) is True
    assert s.isToeplitzMatrix([[1, 2], [2, 2]]) is False
    print("All tests passed")
