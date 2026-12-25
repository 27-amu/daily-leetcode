"""LeetCode 14: Longest Common Prefix (Easy)
https://leetcode.com/problems/longest-common-prefix
"""


# Copy this class to LeetCode.
class Solution:
    def longestCommonPrefix(self, strs):
        prefix = strs[0]
        for word in strs[1:]:
            while not word.startswith(prefix):
                prefix = prefix[:-1]
        return prefix


if __name__ == "__main__":
    s = Solution()
    assert s.longestCommonPrefix(["flower", "flow", "flight"]) == "fl"
    assert s.longestCommonPrefix(["dog", "racecar", "car"]) == ""
    assert s.longestCommonPrefix(["same"]) == "same"
    print("All tests passed")
