"""LeetCode 1389: Create Target Array in the Given Order (Easy)
https://leetcode.com/problems/create-target-array-in-the-given-order
"""


# Copy this class to LeetCode.
class Solution:
    def createTargetArray(self, nums, index):
        target = []
        for i in range(len(nums)):
            target.insert(index[i], nums[i])
        return target


if __name__ == "__main__":
    s = Solution()
    assert s.createTargetArray([0, 1, 2, 3, 4], [0, 1, 2, 2, 1]) == [0, 4, 1, 3, 2]
    assert s.createTargetArray([1], [0]) == [1]
    print("All tests passed")
