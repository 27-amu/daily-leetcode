"""LeetCode 844: Backspace String Compare (Easy)
https://leetcode.com/problems/backspace-string-compare
"""


# Copy this class to LeetCode.
class Solution:
    def backspaceCompare(self, s, t):
        def type_text(text):
            stack = []
            for ch in text:
                if ch != "#":
                    stack.append(ch)
                elif stack:
                    stack.pop()
            return stack

        return type_text(s) == type_text(t)


if __name__ == "__main__":
    s = Solution()
    assert s.backspaceCompare("ab#c", "ad#c") is True
    assert s.backspaceCompare("ab##", "c#d#") is True
    assert s.backspaceCompare("a#c", "b") is False
    assert s.backspaceCompare("a##c", "#a#c") is True
    print("All tests passed")
