"""LeetCode 88: Merge Sorted Array (Easy)
https://leetcode.com/problems/merge-sorted-array
"""


# Copy this class to LeetCode.
class Solution:
    def merge(self, nums1, m, nums2, n):
        i = m - 1
        j = n - 1
        place = m + n - 1
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[place] = nums1[i]
                i -= 1
            else:
                nums1[place] = nums2[j]
                j -= 1
            place -= 1


if __name__ == "__main__":
    s = Solution()
    nums = [1, 2, 3, 0, 0, 0]
    s.merge(nums, 3, [2, 5, 6], 3)
    assert nums == [1, 2, 2, 3, 5, 6]
    nums = [0]
    s.merge(nums, 0, [1], 1)
    assert nums == [1]
    print("All tests passed")
