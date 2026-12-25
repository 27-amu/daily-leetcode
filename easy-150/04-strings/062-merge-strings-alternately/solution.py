"""LeetCode 1768: Merge Strings Alternately (Easy)
https://leetcode.com/problems/merge-strings-alternately
"""


# Copy this class to LeetCode.
class Solution:
    def mergeAlternately(self, word1, word2):
        answer = ""
        for i in range(max(len(word1), len(word2))):
            if i < len(word1):
                answer += word1[i]
            if i < len(word2):
                answer += word2[i]
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.mergeAlternately("abc", "pqr") == "apbqcr"
    assert s.mergeAlternately("ab", "pqrs") == "apbqrs"
    assert s.mergeAlternately("abcd", "pq") == "apbqcd"
    print("All tests passed")
