"""LeetCode 1436: Destination City (Easy)
https://leetcode.com/problems/destination-city
"""


# Copy this class to LeetCode.
class Solution:
    def destCity(self, paths):
        starts = set()
        for start, end in paths:
            starts.add(start)
        for path in paths:
            if path[1] not in starts:
                return path[1]


if __name__ == "__main__":
    s = Solution()
    assert s.destCity([["London", "New York"], ["New York", "Lima"], ["Lima", "Sao Paulo"]]) == "Sao Paulo"
    assert s.destCity([["B", "C"], ["D", "B"], ["C", "A"]]) == "A"
    assert s.destCity([["A", "Z"]]) == "Z"
    print("All tests passed")
