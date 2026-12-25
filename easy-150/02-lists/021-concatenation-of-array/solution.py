"""LeetCode 1929: Concatenation of Array (Easy)
https://leetcode.com/problems/concatenation-of-array
"""


# Copy this class to LeetCode.
class Solution:
    def getConcatenation(self, nums):
        answer = []
        for round_number in range(2):
            for x in nums:
                answer.append(x)
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.getConcatenation([1, 2, 1]) == [1, 2, 1, 1, 2, 1]
    assert s.getConcatenation([5]) == [5, 5]
    print("All tests passed")
