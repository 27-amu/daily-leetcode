"""LeetCode 2351: First Letter to Appear Twice (Easy)
https://leetcode.com/problems/first-letter-to-appear-twice
"""


# Copy this class to LeetCode.
class Solution:
    def repeatedCharacter(self, s):
        seen = set()
        for ch in s:
            if ch in seen:
                return ch
            seen.add(ch)


if __name__ == "__main__":
    s = Solution()
    assert s.repeatedCharacter("abccbaacz") == "c"
    assert s.repeatedCharacter("abcdd") == "d"
    assert s.repeatedCharacter("abba") == "b"
    print("All tests passed")
