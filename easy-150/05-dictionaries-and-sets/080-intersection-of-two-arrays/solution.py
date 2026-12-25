"""LeetCode 349: Intersection of Two Arrays (Easy)
https://leetcode.com/problems/intersection-of-two-arrays
"""


# Copy this class to LeetCode.
class Solution:
    def intersection(self, nums1, nums2):
        first = set(nums1)
        common = set()
        for i in range(len(nums2)):
            if nums2[i] in first:
                common.add(nums2[i])
        return list(common)


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.intersection([1, 2, 2, 1], [2, 2])) == [2]
    assert sorted(s.intersection([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]
    assert s.intersection([1], [2]) == []
    print("All tests passed")
