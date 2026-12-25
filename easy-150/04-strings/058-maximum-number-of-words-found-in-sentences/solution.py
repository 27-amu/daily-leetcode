"""LeetCode 2114: Maximum Number of Words Found in Sentences (Easy)
https://leetcode.com/problems/maximum-number-of-words-found-in-sentences
"""


# Copy this class to LeetCode.
class Solution:
    def mostWordsFound(self, sentences):
        best = 0
        for sentence in sentences:
            words = sentence.split()
            best = max(best, len(words))
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.mostWordsFound(["I like tea", "we both code every day", "hello there"]) == 5
    assert s.mostWordsFound(["please wait", "yes"]) == 2
    print("All tests passed")
