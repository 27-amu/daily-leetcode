# 39. Find Greatest Common Divisor of Array

LeetCode 1979 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/find-greatest-common-divisor-of-array)

## The question

Take the smallest and the biggest number in the list. Return their *greatest common divisor*: the biggest number that divides both of them.

```text
Input:  nums = [18, 12, 30]
Answer: 6
```

## The idea

There is a famous 2000-year-old trick (Euclid's method):

- Replace the pair `(a, b)` with `(b, a % b)`.
- When `b` becomes 0, the answer is `a`.

It works because any number that divides both `a` and `b` also divides the remainder.

## See it step by step

![Step-by-step picture: Find Greatest Common Divisor of Array](steps.svg)

<details>
<summary>The same steps as text</summary>

1. The biggest number is 30. The smallest is 12.
2. The new pair is (12, 6).
3. The new pair is (6, 0). b is 0, so stop. a is the answer.

Answer: 6

</details>

## The code

```python
class Solution:
    def findGCD(self, nums):
        a = max(nums)
        b = min(nums)
        while b > 0:
            a, b = b, a % b
        return a
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — finding the min and max looks at every number. Euclid's method is very fast.
- Memory: **O(1)** — two variables.

## Common mistake

Finding the divisor of the first and last number. You need the **smallest** and **biggest**.

---

[← Maximum Product of Two Elements in an Array](../../02-lists/038-maximum-product-of-two-elements-in-an-array/) · [All 150 questions](../../README.md) · [Maximum Sum With Exactly K Elements →](../../02-lists/040-maximum-sum-with-exactly-k-elements/)
