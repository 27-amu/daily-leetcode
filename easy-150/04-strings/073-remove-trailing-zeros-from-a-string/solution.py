"""LeetCode 2710: Remove Trailing Zeros From a String (Easy)
https://leetcode.com/problems/remove-trailing-zeros-from-a-string
"""


# Copy this class to LeetCode.
class Solution:
    def removeTrailingZeros(self, num):
        last = len(num) - 1
        while num[last] == "0":
            last -= 1
        return num[: last + 1]


if __name__ == "__main__":
    s = Solution()
    assert s.removeTrailingZeros("51230100") == "512301"
    assert s.removeTrailingZeros("123") == "123"
    print("All tests passed")
