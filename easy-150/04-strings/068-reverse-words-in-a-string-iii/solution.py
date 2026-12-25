"""LeetCode 557: Reverse Words in a String III (Easy)
https://leetcode.com/problems/reverse-words-in-a-string-iii
"""


# Copy this class to LeetCode.
class Solution:
    def reverseWords(self, s):
        words = s.split(" ")
        for i in range(len(words)):
            words[i] = words[i][::-1]
        return " ".join(words)


if __name__ == "__main__":
    s = Solution()
    assert s.reverseWords("Let's take LeetCode contest") == "s'teL ekat edoCteeL tsetnoc"
    assert s.reverseWords("Mr Ding") == "rM gniD"
    print("All tests passed")
