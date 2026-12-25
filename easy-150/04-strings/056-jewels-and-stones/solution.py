"""LeetCode 771: Jewels and Stones (Easy)
https://leetcode.com/problems/jewels-and-stones
"""


# Copy this class to LeetCode.
class Solution:
    def numJewelsInStones(self, jewels, stones):
        jewel_set = set(jewels)
        count = 0
        for i in range(len(stones)):
            if stones[i] in jewel_set:
                count += 1
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.numJewelsInStones("aA", "aAAbbbb") == 3
    assert s.numJewelsInStones("z", "ZZ") == 0
    print("All tests passed")
