"""LeetCode 905: Sort Array By Parity (Easy)
https://leetcode.com/problems/sort-array-by-parity
"""


# Copy this class to LeetCode.
class Solution:
    def sortArrayByParity(self, nums):
        place = 0
        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                nums[place], nums[i] = nums[i], nums[place]
                place += 1
        return nums


if __name__ == "__main__":
    s = Solution()
    result = s.sortArrayByParity([3, 1, 2, 4])
    assert [x % 2 for x in result] == [0, 0, 1, 1] and sorted(result) == [1, 2, 3, 4]
    assert s.sortArrayByParity([0]) == [0]
    print("All tests passed")
