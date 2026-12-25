# 143. Power of Two

LeetCode 231 · Easy · Bits · [Solve it on LeetCode](https://leetcode.com/problems/power-of-two)

## The question

Return `True` if `n` is a power of two: 1, 2, 4, 8, 16, 32, ...

```text
Input:  n = 16
Answer: True
```

## The idea

Look at powers of two in binary: `1`, `10`, `100`, `1000`. There is always exactly **one** 1.

If you subtract 1, that 1 becomes 0 and all bits after it become 1: `1000 − 1 = 0111`. The two numbers have no 1 at the same place, so AND (`&`) gives 0.

So: `n & (n - 1) == 0` means power of two.

## See it step by step

![Step-by-step picture: Power of Two](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 16 & 15 = 0. No 1 at the same place, so it is a power of two.

Answer: True

</details>

## The code

```python
class Solution:
    def isPowerOfTwo(self, n):
        if n <= 0:
            return False
        return n & (n - 1) == 0
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(1)** — one calculation.
- Memory: **O(1)** — nothing extra is stored.

## Common mistake

Forgetting 0 and negative numbers. `0 & -1` is 0 too, but 0 is not a power of two.

---

[← Number of 1 Bits](../../12-bits/142-number-of-1-bits/) · [All 150 questions](../../README.md) · [Counting Bits →](../../12-bits/144-counting-bits/)
