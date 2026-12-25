"""LeetCode 345: Reverse Vowels of a String (Easy)
https://leetcode.com/problems/reverse-vowels-of-a-string
"""


# Copy this class to LeetCode.
class Solution:
    def reverseVowels(self, s):
        letters = list(s)
        left = 0
        right = len(s) - 1
        while left < right:
            if letters[left] not in "aeiouAEIOU":
                left += 1
            elif letters[right] not in "aeiouAEIOU":
                right -= 1
            else:
                letters[left], letters[right] = letters[right], letters[left]
                left += 1
                right -= 1
        return "".join(letters)


if __name__ == "__main__":
    s = Solution()
    assert s.reverseVowels("hello") == "holle"
    assert s.reverseVowels("leetcode") == "leotcede"
    assert s.reverseVowels("aA") == "Aa"
    print("All tests passed")
