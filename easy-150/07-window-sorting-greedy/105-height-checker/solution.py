"""LeetCode 1051: Height Checker (Easy)
https://leetcode.com/problems/height-checker
"""


# Copy this class to LeetCode.
class Solution:
    def heightChecker(self, heights):
        expected = sorted(heights)
        wrong = 0
        for i in range(len(heights)):
            if heights[i] != expected[i]:
                wrong += 1
        return wrong


if __name__ == "__main__":
    s = Solution()
    assert s.heightChecker([1, 1, 4, 2, 1, 3]) == 3
    assert s.heightChecker([5, 1, 2, 3, 4]) == 5
    assert s.heightChecker([1, 2, 3, 4, 5]) == 0
    print("All tests passed")
