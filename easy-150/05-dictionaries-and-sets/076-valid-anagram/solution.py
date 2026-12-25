"""LeetCode 242: Valid Anagram (Easy)
https://leetcode.com/problems/valid-anagram
"""


# Copy this class to LeetCode.
class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for i in range(len(t)):
            if count.get(t[i], 0) == 0:
                return False
            count[t[i]] -= 1
        return True


if __name__ == "__main__":
    s = Solution()
    assert s.isAnagram("anagram", "nagaram") is True
    assert s.isAnagram("rat", "car") is False
    assert s.isAnagram("ab", "a") is False
    print("All tests passed")
