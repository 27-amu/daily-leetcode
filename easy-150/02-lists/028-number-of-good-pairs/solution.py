"""LeetCode 1512: Number of Good Pairs (Easy)
https://leetcode.com/problems/number-of-good-pairs
"""


# Copy this class to LeetCode.
class Solution:
    def numIdenticalPairs(self, nums):
        seen = {}
        pairs = 0
        for i in range(len(nums)):
            x = nums[i]
            before = seen.get(x, 0)
            pairs += before
            seen[x] = before + 1
        return pairs


if __name__ == "__main__":
    s = Solution()
    assert s.numIdenticalPairs([1, 2, 3, 1, 1, 3]) == 4
    assert s.numIdenticalPairs([1, 1, 1, 1]) == 6
    assert s.numIdenticalPairs([1, 2, 3]) == 0
    print("All tests passed")
