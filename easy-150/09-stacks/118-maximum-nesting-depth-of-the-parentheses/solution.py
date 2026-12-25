"""LeetCode 1614: Maximum Nesting Depth of the Parentheses (Easy)
https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses
"""


# Copy this class to LeetCode.
class Solution:
    def maxDepth(self, s):
        depth = 0
        deepest = 0
        for i in range(len(s)):
            if s[i] == "(":
                depth += 1
                deepest = max(deepest, depth)
            elif s[i] == ")":
                depth -= 1
        return deepest


if __name__ == "__main__":
    s = Solution()
    assert s.maxDepth("(1+(2*3)+((8)/4))+1") == 3
    assert s.maxDepth("()(())((()()))") == 3
    assert s.maxDepth("1") == 0
    print("All tests passed")
