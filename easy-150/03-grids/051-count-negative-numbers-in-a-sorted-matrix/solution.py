"""LeetCode 1351: Count Negative Numbers in a Sorted Matrix (Easy)
https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix
"""


# Copy this class to LeetCode.
class Solution:
    def countNegatives(self, grid):
        rows = len(grid)
        cols = len(grid[0])
        r = rows - 1
        c = 0
        count = 0
        while r >= 0 and c < cols:
            if grid[r][c] < 0:
                count += cols - c
                r -= 1
            else:
                c += 1
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.countNegatives([[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]]) == 8
    assert s.countNegatives([[3, 2], [1, 0]]) == 0
    print("All tests passed")
