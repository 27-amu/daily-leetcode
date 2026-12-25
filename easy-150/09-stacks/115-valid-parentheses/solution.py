"""LeetCode 20: Valid Parentheses (Easy)
https://leetcode.com/problems/valid-parentheses
"""


# Copy this class to LeetCode.
class Solution:
    def isValid(self, s):
        partner = {")": "(", "]": "[", "}": "{"}
        stack = []
        for i in range(len(s)):
            ch = s[i]
            if ch not in partner:
                stack.append(ch)
            elif stack and stack[-1] == partner[ch]:
                stack.pop()
            else:
                return False
        return len(stack) == 0


if __name__ == "__main__":
    s = Solution()
    assert s.isValid("()") is True
    assert s.isValid("()[]{}") is True
    assert s.isValid("(]") is False
    assert s.isValid("([)]") is False
    assert s.isValid("((") is False
    print("All tests passed")
