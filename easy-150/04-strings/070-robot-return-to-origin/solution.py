"""LeetCode 657: Robot Return to Origin (Easy)
https://leetcode.com/problems/robot-return-to-origin
"""


# Copy this class to LeetCode.
class Solution:
    def judgeCircle(self, moves):
        x = 0
        y = 0
        for i in range(len(moves)):
            if moves[i] == "U":
                y += 1
            elif moves[i] == "D":
                y -= 1
            elif moves[i] == "R":
                x += 1
            else:
                x -= 1
        return x == 0 and y == 0


if __name__ == "__main__":
    s = Solution()
    assert s.judgeCircle("UD") is True
    assert s.judgeCircle("LL") is False
    assert s.judgeCircle("RULD") is True
    print("All tests passed")
