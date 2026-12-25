"""LeetCode 2582: Pass the Pillow (Easy)
https://leetcode.com/problems/pass-the-pillow
"""


# Copy this class to LeetCode.
class Solution:
    def passThePillow(self, n, time):
        person = 1
        step = 1
        for second in range(1, time + 1):
            person += step
            if person == n or person == 1:
                step = -step
        return person


if __name__ == "__main__":
    s = Solution()
    assert s.passThePillow(4, 5) == 2
    assert s.passThePillow(3, 2) == 3
    assert s.passThePillow(2, 4) == 1
    print("All tests passed")
