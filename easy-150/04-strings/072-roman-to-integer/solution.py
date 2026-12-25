"""LeetCode 13: Roman to Integer (Easy)
https://leetcode.com/problems/roman-to-integer
"""


# Copy this class to LeetCode.
class Solution:
    def romanToInt(self, s):
        value = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        total = 0
        for i in range(len(s)):
            now = value[s[i]]
            if i + 1 < len(s) and now < value[s[i + 1]]:
                total -= now
            else:
                total += now
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.romanToInt("III") == 3
    assert s.romanToInt("LVIII") == 58
    assert s.romanToInt("MCMXCIV") == 1994
    assert s.romanToInt("IX") == 9
    print("All tests passed")
