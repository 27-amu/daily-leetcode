"""LeetCode 1450: Number of Students Doing Homework at a Given Time (Easy)
https://leetcode.com/problems/number-of-students-doing-homework-at-a-given-time
"""


# Copy this class to LeetCode.
class Solution:
    def busyStudent(self, startTime, endTime, queryTime):
        count = 0
        for i in range(len(startTime)):
            if startTime[i] <= queryTime <= endTime[i]:
                count += 1
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.busyStudent([1, 2, 3], [3, 2, 7], 4) == 1
    assert s.busyStudent([4], [4], 4) == 1
    print("All tests passed")
