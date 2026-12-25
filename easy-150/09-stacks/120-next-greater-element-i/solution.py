"""LeetCode 496: Next Greater Element I (Easy)
https://leetcode.com/problems/next-greater-element-i
"""


# Copy this class to LeetCode.
class Solution:
    def nextGreaterElement(self, nums1, nums2):
        answer = []
        for x in nums1:
            bigger = -1
            start = nums2.index(x)
            for j in range(start + 1, len(nums2)):
                if nums2[j] > x:
                    bigger = nums2[j]
                    break
            answer.append(bigger)
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.nextGreaterElement([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1]
    assert s.nextGreaterElement([2, 4], [1, 2, 3, 4]) == [3, -1]
    print("All tests passed")
