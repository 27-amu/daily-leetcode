"""LeetCode 412: Fizz Buzz (Easy)
https://leetcode.com/problems/fizz-buzz
"""


# Copy this class to LeetCode.
class Solution:
    def fizzBuzz(self, n):
        answer = []
        for i in range(1, n + 1):
            if i % 15 == 0:
                word = "FizzBuzz"
            elif i % 3 == 0:
                word = "Fizz"
            elif i % 5 == 0:
                word = "Buzz"
            else:
                word = str(i)
            answer.append(word)
        return answer


if __name__ == "__main__":
    s = Solution()
    assert s.fizzBuzz(3) == ["1", "2", "Fizz"]
    assert s.fizzBuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert s.fizzBuzz(15)[-1] == "FizzBuzz"
    print("All tests passed")
