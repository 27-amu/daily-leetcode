"""LeetCode 1502: Can Make Arithmetic Progression From Sequence (Easy)
https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence
"""


# Copy this class to LeetCode.
class Solution:
    def canMakeArithmeticProgression(self, arr):
        arr.sort()
        step = arr[1] - arr[0]
        for i in range(2, len(arr)):
            if arr[i] - arr[i - 1] != step:
                return False
        return True


if __name__ == "__main__":
    s = Solution()
    assert s.canMakeArithmeticProgression([3, 5, 1]) is True
    assert s.canMakeArithmeticProgression([1, 2, 4]) is False
    assert s.canMakeArithmeticProgression([5, 2]) is True
    print("All tests passed")
