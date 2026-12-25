"""LeetCode 205: Isomorphic Strings (Easy)
https://leetcode.com/problems/isomorphic-strings
"""


# Copy this class to LeetCode.
class Solution:
    def isIsomorphic(self, s, t):
        forward = {}
        back = {}
        for i in range(len(s)):
            a = s[i]
            b = t[i]
            if forward.get(a, b) != b or back.get(b, a) != a:
                return False
            forward[a] = b
            back[b] = a
        return True


if __name__ == "__main__":
    s = Solution()
    assert s.isIsomorphic("egg", "add") is True
    assert s.isIsomorphic("foo", "bar") is False
    assert s.isIsomorphic("paper", "title") is True
    assert s.isIsomorphic("badc", "baba") is False
    print("All tests passed")
