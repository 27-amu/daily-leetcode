"""LeetCode 387: First Unique Character in a String (Easy)
https://leetcode.com/problems/first-unique-character-in-a-string
"""


# Copy this class to LeetCode.
class Solution:
    def firstUniqChar(self, s):
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for i in range(len(s)):
            if count[s[i]] == 1:
                return i
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.firstUniqChar("leetcode") == 0
    assert s.firstUniqChar("loveleetcode") == 2
    assert s.firstUniqChar("aabb") == -1
    print("All tests passed")
