"""LeetCode 219: Contains Duplicate II (Easy)
https://leetcode.com/problems/contains-duplicate-ii
"""


# Copy this class to LeetCode.
class Solution:
    def containsNearbyDuplicate(self, nums, k):
        last = {}
        for i in range(len(nums)):
            x = nums[i]
            if x in last and i - last[x] <= k:
                return True
            last[x] = i
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.containsNearbyDuplicate([1, 2, 3, 1], 3) is True
    assert s.containsNearbyDuplicate([1, 0, 1, 1], 1) is True
    assert s.containsNearbyDuplicate([1, 2, 3, 1, 2, 3], 2) is False
    print("All tests passed")
