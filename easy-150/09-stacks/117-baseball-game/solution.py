"""LeetCode 682: Baseball Game (Easy)
https://leetcode.com/problems/baseball-game
"""


# Copy this class to LeetCode.
class Solution:
    def calPoints(self, operations):
        stack = []
        for i in range(len(operations)):
            op = operations[i]
            if op == "+":
                stack.append(stack[-1] + stack[-2])
            elif op == "D":
                stack.append(stack[-1] * 2)
            elif op == "C":
                stack.pop()
            else:
                stack.append(int(op))
        return sum(stack)


if __name__ == "__main__":
    s = Solution()
    assert s.calPoints(["5", "2", "C", "D", "+"]) == 30
    assert s.calPoints(["5", "-2", "4", "C", "D", "9", "+", "+"]) == 27
    assert s.calPoints(["1", "C"]) == 0
    print("All tests passed")
