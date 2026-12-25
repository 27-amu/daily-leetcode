"""LeetCode 2011: Final Value of Variable After Performing Operations (Easy)
https://leetcode.com/problems/final-value-of-variable-after-performing-operations
"""


# Copy this class to LeetCode.
class Solution:
    def finalValueAfterOperations(self, operations):
        x = 0
        for op in operations:
            if "+" in op:
                x += 1
            else:
                x -= 1
        return x


if __name__ == "__main__":
    s = Solution()
    assert s.finalValueAfterOperations(["--X", "X++", "X++"]) == 1
    assert s.finalValueAfterOperations(["++X", "++X", "X++"]) == 3
    assert s.finalValueAfterOperations(["X++", "++X", "--X", "X--"]) == 0
    print("All tests passed")
