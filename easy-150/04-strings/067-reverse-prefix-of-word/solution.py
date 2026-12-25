"""LeetCode 2000: Reverse Prefix of Word (Easy)
https://leetcode.com/problems/reverse-prefix-of-word
"""


# Copy this class to LeetCode.
class Solution:
    def reversePrefix(self, word, ch):
        i = word.find(ch)
        if i == -1:
            return word
        first = word[: i + 1]
        rest = word[i + 1 :]
        return first[::-1] + rest


if __name__ == "__main__":
    s = Solution()
    assert s.reversePrefix("abcdefd", "d") == "dcbaefd"
    assert s.reversePrefix("xyxzxe", "z") == "zxyxxe"
    assert s.reversePrefix("abcd", "z") == "abcd"
    print("All tests passed")
