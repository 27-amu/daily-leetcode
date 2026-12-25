"""LeetCode 520: Detect Capital (Easy)
https://leetcode.com/problems/detect-capital
"""


# Copy this class to LeetCode.
class Solution:
    def detectCapitalUse(self, word):
        capitals = 0
        for i in range(len(word)):
            if word[i].isupper():
                capitals += 1
        if capitals == len(word) or capitals == 0:
            return True
        return capitals == 1 and word[0].isupper()


if __name__ == "__main__":
    s = Solution()
    assert s.detectCapitalUse("USA") is True
    assert s.detectCapitalUse("FlaG") is False
    assert s.detectCapitalUse("leetcode") is True
    assert s.detectCapitalUse("fLag") is False
    print("All tests passed")
