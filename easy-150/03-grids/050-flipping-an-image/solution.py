"""LeetCode 832: Flipping an Image (Easy)
https://leetcode.com/problems/flipping-an-image
"""


# Copy this class to LeetCode.
class Solution:
    def flipAndInvertImage(self, image):
        answer = []
        for row in image:
            flipped = row[::-1]
            inverted = [1 - x for x in flipped]
            answer.append(inverted)
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.flipAndInvertImage([[1, 1, 0], [1, 0, 1], [0, 0, 0]]) == [[1, 0, 0], [0, 1, 0], [1, 1, 1]]
    assert s.flipAndInvertImage([[0]]) == [[1]]
    print("All tests passed")
