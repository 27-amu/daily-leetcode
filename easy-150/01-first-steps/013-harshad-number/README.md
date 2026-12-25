# 13. Harshad Number

LeetCode 3099 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/harshad-number)

## The question

A number is a *Harshad* number if it can be divided by the sum of its own digits. If `x` is one, return the digit sum. If not, return `-1`.

```text
Input:  x = 18
Answer: 9
```

## The idea

Two small jobs:

1. Find the digit sum with the `% 10` and `// 10` trick.
2. Check `x % digit_sum == 0`.

## See it step by step

![Step-by-step picture: Harshad Number](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Add the last digit. The sum so far is 8. Left: 1
2. Add the last digit. The sum so far is 9. No digits left.
3. Is 18 divisible by 9? 18 % 9 = 0, so yes.

Answer: 9

</details>

## The code

```python
class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x):
        digit_sum = 0
        rest = x
        while rest > 0:
            digit_sum += rest % 10
            rest //= 10
        if x % digit_sum == 0:
            return digit_sum
        return -1
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(d)** — d is the number of digits.
- Memory: **O(1)** — two small variables.

## Common mistake

Changing `x` in the loop and then testing `x % digit_sum`. By then `x` is 0. Use a copy.

---

[← Sign of the Product of an Array](../../01-first-steps/012-sign-of-the-product-of-an-array/) · [All 150 questions](../../README.md) · [A Number After a Double Reversal →](../../01-first-steps/014-a-number-after-a-double-reversal/)
