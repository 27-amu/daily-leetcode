"""LeetCode 169: Majority Element (Easy)
https://leetcode.com/problems/majority-element
"""


# Copy this class to LeetCode.
class Solution:
    def majorityElement(self, nums):
        candidate = None
        votes = 0
        for i in range(len(nums)):
            if votes == 0:
                candidate = nums[i]
            if nums[i] == candidate:
                votes += 1
            else:
                votes -= 1
        return candidate


if __name__ == "__main__":
    s = Solution()
    assert s.majorityElement([3, 2, 3]) == 3
    assert s.majorityElement([2, 2, 1, 1, 1, 2, 2]) == 2
    assert s.majorityElement([1]) == 1
    print("All tests passed")
