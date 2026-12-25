"""LeetCode 1748: Sum of Unique Elements (Easy)
https://leetcode.com/problems/sum-of-unique-elements
"""


# Copy this class to LeetCode.
class Solution:
    def sumOfUnique(self, nums):
        count = {}
        for x in nums:
            count[x] = count.get(x, 0) + 1
        total = 0
        for x in count:
            if count[x] == 1:
                total += x
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.sumOfUnique([1, 2, 3, 2]) == 4
    assert s.sumOfUnique([1, 1, 1, 1, 1]) == 0
    assert s.sumOfUnique([1, 2, 3, 4, 5]) == 15
    print("All tests passed")
