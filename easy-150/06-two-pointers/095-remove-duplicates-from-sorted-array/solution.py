"""LeetCode 26: Remove Duplicates from Sorted Array (Easy)
https://leetcode.com/problems/remove-duplicates-from-sorted-array
"""


# Copy this class to LeetCode.
class Solution:
    def removeDuplicates(self, nums):
        place = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                nums[place] = nums[i]
                place += 1
        return place


if __name__ == "__main__":
    s = Solution()
    nums = [1, 1, 2]
    assert s.removeDuplicates(nums) == 2 and nums[:2] == [1, 2]
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    assert s.removeDuplicates(nums) == 5 and nums[:5] == [0, 1, 2, 3, 4]
    print("All tests passed")
