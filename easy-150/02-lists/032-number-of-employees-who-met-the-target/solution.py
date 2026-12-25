"""LeetCode 2798: Number of Employees Who Met the Target (Easy)
https://leetcode.com/problems/number-of-employees-who-met-the-target
"""


# Copy this class to LeetCode.
class Solution:
    def numberOfEmployeesWhoMetTarget(self, hours, target):
        count = 0
        for i in range(len(hours)):
            if hours[i] >= target:
                count += 1
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.numberOfEmployeesWhoMetTarget([0, 1, 2, 3, 4], 2) == 3
    assert s.numberOfEmployeesWhoMetTarget([5, 1, 4, 2, 2], 6) == 0
    print("All tests passed")
