"""LeetCode 1678: Goal Parser Interpretation (Easy)
https://leetcode.com/problems/goal-parser-interpretation
"""


# Copy this class to LeetCode.
class Solution:
    def interpret(self, command):
        answer = ""
        i = 0
        while i < len(command):
            if command[i] == "G":
                answer += "G"
                i += 1
            elif command[i + 1] == ")":
                answer += "o"
                i += 2
            else:
                answer += "al"
                i += 4
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.interpret("G()(al)") == "Goal"
    assert s.interpret("G()()()()(al)") == "Gooooal"
    assert s.interpret("(al)G(al)()()G") == "alGalooG"
    print("All tests passed")
