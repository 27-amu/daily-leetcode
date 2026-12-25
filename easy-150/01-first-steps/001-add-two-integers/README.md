# 1. Add Two Integers

LeetCode 2235 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/add-two-integers)

## The question

You get two whole numbers, `num1` and `num2`. Return their sum.

```text
Input:  num1 = 12, num2 = 5
Answer: 17
```

## The idea

This is the "hello world" of LeetCode. It teaches the shape of every solution:

1. LeetCode **gives** you the inputs (`num1` and `num2`).
2. You do the work.
3. You **return** the answer. You do not print it.

## See it step by step

![Step-by-step picture: Add Two Integers](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Put both numbers together: 12 + 5 = 17

Answer: 17

</details>

## The code

```python
class Solution:
    def sum(self, num1, num2):
        total = num1 + num2
        return total
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(1)** — one addition, no matter how big the numbers are.
- Memory: **O(1)** — we store one number.

## Common mistake

Using `print(total)` instead of `return total`. LeetCode only looks at what you return.

---

[All 150 questions](../../README.md) · [Convert the Temperature →](../../01-first-steps/002-convert-the-temperature/)
