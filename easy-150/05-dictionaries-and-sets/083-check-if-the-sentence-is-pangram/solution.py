"""LeetCode 1832: Check if the Sentence Is Pangram (Easy)
https://leetcode.com/problems/check-if-the-sentence-is-pangram
"""


# Copy this class to LeetCode.
class Solution:
    def checkIfPangram(self, sentence):
        letters = set(sentence)
        return len(letters) == 26


if __name__ == "__main__":
    s = Solution()
    assert s.checkIfPangram("thequickbrownfoxjumpsoverthelazydog") is True
    assert s.checkIfPangram("leetcode") is False
    print("All tests passed")
