"""LeetCode 867: Transpose Matrix (Easy)
https://leetcode.com/problems/transpose-matrix
"""


# Copy this class to LeetCode.
class Solution:
    def transpose(self, matrix):
        answer = []
        for c in range(len(matrix[0])):
            new_row = []
            for r in range(len(matrix)):
                new_row.append(matrix[r][c])
            answer.append(new_row)
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.transpose([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    assert s.transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    print("All tests passed")
