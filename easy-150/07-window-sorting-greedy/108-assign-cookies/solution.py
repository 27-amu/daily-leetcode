"""LeetCode 455: Assign Cookies (Easy)
https://leetcode.com/problems/assign-cookies
"""


# Copy this class to LeetCode.
class Solution:
    def findContentChildren(self, g, s):
        g.sort()
        s.sort()
        child = 0
        for cookie in range(len(s)):
            if child < len(g) and s[cookie] >= g[child]:
                child += 1
        return child


if __name__ == "__main__":
    s = Solution()
    assert s.findContentChildren([1, 2, 3], [1, 1]) == 1
    assert s.findContentChildren([1, 2], [1, 2, 3]) == 2
    assert s.findContentChildren([5], []) == 0
    print("All tests passed")
