"""LeetCode 1295: Find Numbers with Even Number of Digits (Easy)
https://leetcode.com/problems/find-numbers-with-even-number-of-digits
"""


# Copy this class to LeetCode.
class Solution:
    def findNumbers(self, nums):
        count = 0
        for x in nums:
            digits = len(str(x))
            if digits % 2 == 0:
                count += 1
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.findNumbers([12, 345, 2, 6, 7896]) == 2
    assert s.findNumbers([555, 901, 482, 1771]) == 1
    print("All tests passed")
