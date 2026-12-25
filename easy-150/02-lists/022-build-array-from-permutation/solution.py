"""LeetCode 1920: Build Array from Permutation (Easy)
https://leetcode.com/problems/build-array-from-permutation
"""


# Copy this class to LeetCode.
class Solution:
    def buildArray(self, nums):
        answer = []
        for i in range(len(nums)):
            j = nums[i]
            answer.append(nums[j])
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.buildArray([0, 2, 1, 5, 3, 4]) == [0, 1, 2, 4, 5, 3]
    assert s.buildArray([5, 0, 1, 2, 3, 4]) == [4, 5, 0, 1, 2, 3]
    print("All tests passed")
