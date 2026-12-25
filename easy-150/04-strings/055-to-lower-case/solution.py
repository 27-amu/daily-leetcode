"""LeetCode 709: To Lower Case (Easy)
https://leetcode.com/problems/to-lower-case
"""


# Copy this class to LeetCode.
class Solution:
    def toLowerCase(self, s):
        answer = ""
        for ch in s:
            if "A" <= ch <= "Z":
                answer += chr(ord(ch) + 32)
            else:
                answer += ch
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.toLowerCase("Hello") == "hello"
    assert s.toLowerCase("here") == "here"
    assert s.toLowerCase("A-1 Z") == "a-1 z"
    print("All tests passed")
