"""LeetCode 977: Squares of a Sorted Array (Easy)
https://leetcode.com/problems/squares-of-a-sorted-array
"""


# Copy this class to LeetCode.
class Solution:
    def sortedSquares(self, nums):
        left = 0
        right = len(nums) - 1
        answer = [0] * len(nums)
        for place in range(len(nums) - 1, -1, -1):
            a = nums[left] ** 2
            b = nums[right] ** 2
            if a > b:
                answer[place] = a
                left += 1
            else:
                answer[place] = b
                right -= 1
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.sortedSquares([-4, -1, 0, 3, 10]) == [0, 1, 9, 16, 100]
    assert s.sortedSquares([-7, -3, 2, 3, 11]) == [4, 9, 9, 49, 121]
    print("All tests passed")
