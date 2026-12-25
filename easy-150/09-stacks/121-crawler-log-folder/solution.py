"""LeetCode 1598: Crawler Log Folder (Easy)
https://leetcode.com/problems/crawler-log-folder
"""


# Copy this class to LeetCode.
class Solution:
    def minOperations(self, logs):
        depth = 0
        for i in range(len(logs)):
            if logs[i] == "../":
                depth = max(0, depth - 1)
            elif logs[i] != "./":
                depth += 1
        return depth


if __name__ == "__main__":
    s = Solution()
    assert s.minOperations(["d1/", "d2/", "../", "d21/", "./"]) == 2
    assert s.minOperations(["d1/", "../", "../", "../"]) == 0
    print("All tests passed")
