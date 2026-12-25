"""LeetCode 1470: Shuffle the Array (Easy)
https://leetcode.com/problems/shuffle-the-array
"""


# Copy this class to LeetCode.
class Solution:
    def shuffle(self, nums, n):
        answer = []
        for i in range(n):
            answer.append(nums[i])
            answer.append(nums[i + n])
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.shuffle([2, 5, 1, 3, 4, 7], 3) == [2, 3, 5, 4, 1, 7]
    assert s.shuffle([1, 1, 2, 2], 2) == [1, 2, 1, 2]
    print("All tests passed")
