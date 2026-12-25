"""LeetCode 2942: Find Words Containing Character (Easy)
https://leetcode.com/problems/find-words-containing-character
"""


# Copy this class to LeetCode.
class Solution:
    def findWordsContaining(self, words, x):
        answer = []
        for i in range(len(words)):
            if x in words[i]:
                answer.append(i)
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.findWordsContaining(["leet", "code"], "e") == [0, 1]
    assert s.findWordsContaining(["abc", "bcd", "aaaa", "cbc"], "a") == [0, 2]
    assert s.findWordsContaining(["abc", "bcd"], "z") == []
    print("All tests passed")
