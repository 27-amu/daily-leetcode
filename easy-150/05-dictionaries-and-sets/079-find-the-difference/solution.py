"""LeetCode 389: Find the Difference (Easy)
https://leetcode.com/problems/find-the-difference
"""


# Copy this class to LeetCode.
class Solution:
    def findTheDifference(self, s, t):
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for ch in t:
            if count.get(ch, 0) == 0:
                return ch
            count[ch] -= 1


if __name__ == "__main__":
    s = Solution()
    assert s.findTheDifference("abcd", "abcde") == "e"
    assert s.findTheDifference("", "y") == "y"
    assert s.findTheDifference("a", "aa") == "a"
    print("All tests passed")
