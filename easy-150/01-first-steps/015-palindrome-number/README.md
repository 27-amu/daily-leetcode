# 15. Palindrome Number

LeetCode 9 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/palindrome-number)

## The question

Return `True` if the number reads the same from left to right and from right to left. For example 121 is a palindrome. −121 is not, because of the minus sign.

```text
Input:  x = 121
Answer: True
```

## The idea

Build the reversed number digit by digit:

- Take the last digit with `% 10`.
- Push it onto the end of `reversed_num` with `reversed_num * 10 + digit`.

At the end, compare it with the original.

## See it step by step

![Step-by-step picture: Palindrome Number](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Take 1 from the end and push it in. Reversed so far: 1
2. Take 2 from the end and push it in. Reversed so far: 12
3. Take 1 from the end and push it in. Reversed so far: 121
4. Compare: 121 and 121 are the same.

Answer: True

</details>

## The code

```python
class Solution:
    def isPalindrome(self, x):
        if x < 0:
            return False
        rest = x
        reversed_num = 0
        while rest > 0:
            digit = rest % 10
            reversed_num = reversed_num * 10 + digit
            rest //= 10
        return reversed_num == x
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(d)** — one step for each digit.
- Memory: **O(1)** — two extra numbers.

## Common mistake

Comparing with `rest` at the end. `rest` is 0 by then. Compare with the original `x`.

---

[← A Number After a Double Reversal](../../01-first-steps/014-a-number-after-a-double-reversal/) · [All 150 questions](../../README.md) · [Count of Matches in Tournament →](../../01-first-steps/016-count-of-matches-in-tournament/)
