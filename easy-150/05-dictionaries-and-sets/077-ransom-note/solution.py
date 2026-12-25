"""LeetCode 383: Ransom Note (Easy)
https://leetcode.com/problems/ransom-note
"""


# Copy this class to LeetCode.
class Solution:
    def canConstruct(self, ransomNote, magazine):
        shop = {}
        for ch in magazine:
            shop[ch] = shop.get(ch, 0) + 1
        for i in range(len(ransomNote)):
            ch = ransomNote[i]
            if shop.get(ch, 0) == 0:
                return False
            shop[ch] -= 1
        return True


if __name__ == "__main__":
    s = Solution()
    assert s.canConstruct("a", "b") is False
    assert s.canConstruct("aa", "ab") is False
    assert s.canConstruct("aa", "aab") is True
    print("All tests passed")
