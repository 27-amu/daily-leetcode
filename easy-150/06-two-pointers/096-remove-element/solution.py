"""LeetCode 27: Remove Element (Easy)
https://leetcode.com/problems/remove-element
"""


# Copy this class to LeetCode.
class Solution:
    def removeElement(self, nums, val):
        place = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[place] = nums[i]
                place += 1
        return place


if __name__ == "__main__":
    s = Solution()
    nums = [3, 2, 2, 3]
    assert s.removeElement(nums, 3) == 2 and nums[:2] == [2, 2]
    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    assert s.removeElement(nums, 2) == 5 and sorted(nums[:5]) == [0, 0, 1, 3, 4]
    print("All tests passed")
