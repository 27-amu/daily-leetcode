"""LeetCode 118: Pascal's Triangle (Easy)
https://leetcode.com/problems/pascals-triangle
"""


# Copy this class to LeetCode.
class Solution:
    def generate(self, numRows):
        triangle = []
        for i in range(numRows):
            row = [1] * (i + 1)
            for j in range(1, i):
                above = triangle[i - 1]
                row[j] = above[j - 1] + above[j]
            triangle.append(row)
        return triangle


if __name__ == "__main__":
    s = Solution()
    assert s.generate(1) == [[1]]
    assert s.generate(5) == [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    print("All tests passed")
