# 11. Number of Common Factors

LeetCode 2427 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/number-of-common-factors)

## The question

Count the numbers that divide **both** `a` and `b` with no remainder.

```text
Input:  a = 6, b = 12
Answer: 4
```

## The idea

A factor of a number can never be bigger than the number. So a common factor can never be bigger than the **smaller** of `a` and `b`.

Try every `x` from 1 up to `min(a, b)`. Count it if it divides both.

## See it step by step

![Step-by-step picture: Number of Common Factors](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 1 divides 6 and 1 divides 12. Count it.
2. 2 divides 6 and 2 divides 12. Count it.
3. 3 divides 6 and 3 divides 12. Count it.
4. 4 does not divide both. Skip it.
5. 5 does not divide both. Skip it.
6. 6 divides 6 and 6 divides 12. Count it.

Answer: 4

</details>

## The code

```python
class Solution:
    def commonFactors(self, a, b):
        count = 0
        for x in range(1, min(a, b) + 1):
            if a % x == 0 and b % x == 0:
                count += 1
        return count
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(min(a, b))** — we try each number up to the smaller one.
- Memory: **O(1)** — one counter.

## Common mistake

Starting the loop at 0. Dividing by 0 is an error.

---

[← Count Odd Numbers in an Interval Range](../../01-first-steps/010-count-odd-numbers-in-an-interval-range/) · [All 150 questions](../../README.md) · [Sign of the Product of an Array →](../../01-first-steps/012-sign-of-the-product-of-an-array/)
