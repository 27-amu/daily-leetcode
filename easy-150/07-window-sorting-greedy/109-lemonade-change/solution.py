"""LeetCode 860: Lemonade Change (Easy)
https://leetcode.com/problems/lemonade-change
"""


# Copy this class to LeetCode.
class Solution:
    def lemonadeChange(self, bills):
        fives = 0
        tens = 0
        for i in range(len(bills)):
            if bills[i] == 5:
                fives += 1
            elif bills[i] == 10:
                fives -= 1
                tens += 1
            elif tens > 0:
                tens -= 1
                fives -= 1
            else:
                fives -= 3
            if fives < 0:
                return False
        return True


if __name__ == "__main__":
    s = Solution()
    assert s.lemonadeChange([5, 5, 5, 10, 20]) is True
    assert s.lemonadeChange([5, 5, 10, 10, 20]) is False
    assert s.lemonadeChange([10]) is False
    print("All tests passed")
