"""LeetCode 1844: Replace All Digits with Characters (Easy)
https://leetcode.com/problems/replace-all-digits-with-characters
"""


# Copy this class to LeetCode.
class Solution:
    def replaceDigits(self, s):
        answer = ""
        for i in range(len(s)):
            if i % 2 == 0:
                answer += s[i]
            else:
                moved = ord(s[i - 1]) + int(s[i])
                answer += chr(moved)
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.replaceDigits("a1c1e1") == "abcdef"
    assert s.replaceDigits("a1b2c3d4e") == "abbdcfdhe"
    print("All tests passed")
