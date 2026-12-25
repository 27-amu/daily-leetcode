"""LeetCode 1207: Unique Number of Occurrences (Easy)
https://leetcode.com/problems/unique-number-of-occurrences
"""


# Copy this class to LeetCode.
class Solution:
    def uniqueOccurrences(self, arr):
        count = {}
        for x in arr:
            count[x] = count.get(x, 0) + 1
        counts = list(count.values())
        return len(counts) == len(set(counts))


if __name__ == "__main__":
    s = Solution()
    assert s.uniqueOccurrences([1, 2, 2, 1, 1, 3]) is True
    assert s.uniqueOccurrences([1, 2]) is False
    assert s.uniqueOccurrences([-3, 0, 1, -3, 1, 1, 1, -3, 10, 0]) is True
    print("All tests passed")
