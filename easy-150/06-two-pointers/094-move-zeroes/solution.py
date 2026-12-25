"""LeetCode 283: Move Zeroes (Easy)
https://leetcode.com/problems/move-zeroes
"""


# Copy this class to LeetCode.
class Solution:
    def moveZeroes(self, nums):
        place = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[place], nums[i] = nums[i], nums[place]
                place += 1


if __name__ == "__main__":
    s = Solution()
    nums = [0, 1, 0, 3, 12]
    s.moveZeroes(nums)
    assert nums == [1, 3, 12, 0, 0]
    nums = [0]
    s.moveZeroes(nums)
    assert nums == [0]
    print("All tests passed")
