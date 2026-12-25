# 12. Sign of the Product of an Array

LeetCode 1822 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/sign-of-the-product-of-an-array)

## The question

Imagine multiplying all numbers in the list. Return `1` if the result is positive, `-1` if it is negative, `0` if it is zero. You only need the **sign**.

```text
Input:  nums = [-1, 4, -3, -2]
Answer: -1
```

## The idea

We do not need the real product. Only the sign matters:

- One zero makes the whole product 0.
- Every negative number **flips** the sign.
- Positive numbers change nothing.

## See it step by step

![Step-by-step picture: Sign of the Product of an Array](steps.svg)

<details>
<summary>The same steps as text</summary>

1. -1 is negative, so flip the sign. Sign is now -1.
2. 4 is positive. The sign stays -1.
3. -3 is negative, so flip the sign. Sign is now 1.
4. -2 is negative, so flip the sign. Sign is now -1.

Answer: -1

</details>

## The code

```python
class Solution:
    def arraySign(self, nums):
        sign = 1
        for x in nums:
            if x == 0:
                return 0
            if x < 0:
                sign = -sign
        return sign
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — we look at each number once.
- Memory: **O(1)** — one variable.

## Common mistake

Really multiplying everything. The number gets huge for no reason (and overflows in Java or C++).

---

[← Number of Common Factors](../../01-first-steps/011-number-of-common-factors/) · [All 150 questions](../../README.md) · [Harshad Number →](../../01-first-steps/013-harshad-number/)
