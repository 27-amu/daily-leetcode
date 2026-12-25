"""LeetCode 2469: Convert the Temperature (Easy)
https://leetcode.com/problems/convert-the-temperature
"""


# Copy this class to LeetCode.
class Solution:
    def convertTemperature(self, celsius):
        kelvin = celsius + 273.15
        fahrenheit = celsius * 1.80 + 32
        return [kelvin, fahrenheit]


if __name__ == "__main__":
    s = Solution()
    assert [round(v, 2) for v in s.convertTemperature(30)] == [303.15, 86.0]
    assert [round(v, 2) for v in s.convertTemperature(0)] == [273.15, 32.0]
    print("All tests passed")
