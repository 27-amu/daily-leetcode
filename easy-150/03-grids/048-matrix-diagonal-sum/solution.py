"""LeetCode 1572: Matrix Diagonal Sum (Easy)
https://leetcode.com/problems/matrix-diagonal-sum
"""


# Copy this class to LeetCode.
class Solution:
    def diagonalSum(self, mat):
        n = len(mat)
        total = 0
        for i in range(n):
            other = n - 1 - i
            total += mat[i][i]
            if other != i:
                total += mat[i][other]
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.diagonalSum([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == 25
    assert s.diagonalSum([[5]]) == 5
    assert s.diagonalSum([[1, 2], [3, 4]]) == 10
    print("All tests passed")
