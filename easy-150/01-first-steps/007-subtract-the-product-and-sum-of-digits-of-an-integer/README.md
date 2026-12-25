# 7. Subtract the Product and Sum of Digits of an Integer

LeetCode 1281 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer)

## The question

Take all digits of `n`. Multiply them together. Also add them together. Return **product − sum**.

```text
Input:  n = 234
Answer: 15
```

## The idea

We need the digits one by one. This trick is used in many problems, so learn it well:

- `n % 10` gives the **last digit**. (`234 % 10 = 4`)
- `n // 10` **removes** the last digit. (`234 // 10 = 23`)

Repeat until `n` becomes 0. Start `product` at 1, because anything multiplied by 0 stays 0.

## See it step by step

![Step-by-step picture: Subtract the Product and Sum of Digits of an Integer](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Take the last digit, 4. Multiply it in, add it in. Left over: 23
2. Take the last digit, 3. Multiply it in, add it in. Left over: 2
3. Take the last digit, 2. Multiply it in, add it in. No digits left.
4. Product minus sum: 24 − 9 = 15

Answer: 15

</details>

## The code

```python
class Solution:
    def subtractProductAndSum(self, n):
        product = 1
        total = 0
        while n > 0:
            digit = n % 10
            product *= digit
            total += digit
            n //= 10
        return product - total
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(d)** — d is how many digits n has. One loop step for each digit.
- Memory: **O(1)** — only three small variables.

## Common mistake

Starting `product` at 0. Then the product is always 0.

---

[← Fizz Buzz](../../01-first-steps/006-fizz-buzz/) · [All 150 questions](../../README.md) · [Number of Steps to Reduce a Number to Zero →](../../01-first-steps/008-number-of-steps-to-reduce-a-number-to-zero/)
