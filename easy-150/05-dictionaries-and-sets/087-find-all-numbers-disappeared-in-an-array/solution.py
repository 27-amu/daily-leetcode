"""LeetCode 448: Find All Numbers Disappeared in an Array (Easy)
https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array
"""


# Copy this class to LeetCode.
class Solution:
    def findDisappearedNumbers(self, nums):
        present = set(nums)
        missing = []
        for x in range(1, len(nums) + 1):
            if x not in present:
                missing.append(x)
        return missing


if __name__ == "__main__":
    s = Solution()
    assert s.findDisappearedNumbers([4, 3, 2, 7, 8, 2, 3, 1]) == [5, 6]
    assert s.findDisappearedNumbers([1, 1]) == [2]
    print("All tests passed")
