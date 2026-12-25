# 3. Smallest Even Multiple

LeetCode 2413 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/smallest-even-multiple)

## The question

You get a positive number `n`. Return the smallest number that can be divided by **both** 2 and `n`.

```text
Input:  n = 5
Answer: 10
```

## The idea

Look at two cases:

- `n` is even, like 6. It can already be divided by 2 and by itself. The answer is `n`.
- `n` is odd, like 5. The next multiple of 5 is 10, and 10 is even. The answer is `n * 2`.

`n % 2` gives the remainder after dividing by 2. It is `0` for even numbers and `1` for odd numbers.

## See it step by step

![Step-by-step picture: Smallest Even Multiple](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Divide 5 by 2. The remainder is 1, so 5 is odd.
2. 5 is odd, so double it. 10 can be divided by 2 and by 5.

Answer: 10

</details>

## The code

```python
class Solution:
    def smallestEvenMultiple(self, n):
        remainder = n % 2
        if remainder == 0:
            return n
        return n * 2
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(1)** — one check.
- Memory: **O(1)** — nothing extra is stored.

## Common mistake

Always returning `n * 2`. For `n = 6` that gives 12, but 6 is smaller and already works.

---

[← Convert the Temperature](../../01-first-steps/002-convert-the-temperature/) · [All 150 questions](../../README.md) · [Find the Maximum Achievable Number →](../../01-first-steps/004-find-the-maximum-achievable-number/)
