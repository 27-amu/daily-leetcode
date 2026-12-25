"""LeetCode 1431: Kids With the Greatest Number of Candies (Easy)
https://leetcode.com/problems/kids-with-the-greatest-number-of-candies
"""


# Copy this class to LeetCode.
class Solution:
    def kidsWithCandies(self, candies, extraCandies):
        most = max(candies)
        answer = []
        for i in range(len(candies)):
            answer.append(candies[i] + extraCandies >= most)
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.kidsWithCandies([2, 3, 5, 1, 3], 3) == [True, True, True, False, True]
    assert s.kidsWithCandies([4, 2, 1, 1, 2], 1) == [True, False, False, False, False]
    print("All tests passed")
