"""LeetCode 1365: How Many Numbers Are Smaller Than the Current Number (Easy)
https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number
"""


# Copy this class to LeetCode.
class Solution:
    def smallerNumbersThanCurrent(self, nums):
        ordered = sorted(nums)
        smaller = {}
        for i in range(len(ordered)):
            if ordered[i] not in smaller:
                smaller[ordered[i]] = i
        return [smaller[x] for x in nums]


if __name__ == "__main__":
    s = Solution()
    assert s.smallerNumbersThanCurrent([8, 1, 2, 2, 3]) == [4, 0, 1, 1, 3]
    assert s.smallerNumbersThanCurrent([6, 5, 4, 8]) == [2, 1, 0, 3]
    assert s.smallerNumbersThanCurrent([7, 7, 7, 7]) == [0, 0, 0, 0]
    print("All tests passed")
