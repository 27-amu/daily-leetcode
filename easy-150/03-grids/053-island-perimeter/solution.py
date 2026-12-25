"""LeetCode 463: Island Perimeter (Easy)
https://leetcode.com/problems/island-perimeter
"""


# Copy this class to LeetCode.
class Solution:
    def islandPerimeter(self, grid):
        edge = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    touching = 0
                    if r > 0 and grid[r - 1][c] == 1:
                        touching += 1
                    if c > 0 and grid[r][c - 1] == 1:
                        touching += 1
                    edge += 4 - 2 * touching
        return edge


if __name__ == "__main__":
    s = Solution()
    assert s.islandPerimeter([[0, 1, 0, 0], [1, 1, 1, 0], [0, 1, 0, 0], [1, 1, 0, 0]]) == 16
    assert s.islandPerimeter([[1]]) == 4
    assert s.islandPerimeter([[1, 0]]) == 4
    print("All tests passed")
