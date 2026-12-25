# 142. Number of 1 Bits

LeetCode 191 · Easy · Bits · [Solve it on LeetCode](https://leetcode.com/problems/number-of-1-bits)

## The question

Every number is stored as bits (0s and 1s). Return how many 1s the number `n` has. Example: 11 is `1011` in binary, so the answer is 3.

```text
Input:  n = 11
Answer: 3
```

## The idea

It is the same as taking digits from a number, but in binary:

- `n % 2` gives the **last bit**
- `n // 2` **removes** the last bit

(You will often see `n & 1` and `n >> 1`. They do exactly the same.)

## See it step by step

![Step-by-step picture: Number of 1 Bits](steps.svg)

<details>
<summary>The same steps as text</summary>

1. The last bit is 1. Count it. Then remove it.
2. The last bit is 1. Count it. Then remove it.
3. The last bit is 0. Nothing to count. Then remove it.
4. The last bit is 1. Count it. Then remove it.

Answer: 3

</details>

## The code

```python
class Solution:
    def hammingWeight(self, n):
        count = 0
        while n > 0:
            count += n % 2
            n = n // 2
        return count
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(log n)** — one step for each bit.
- Memory: **O(1)** — one counter.

## Common mistake

Counting the 1s in the normal number. The number 11 has two 1s when you write it, but **three** 1s in binary.

---

[← Single Number](../../12-bits/141-single-number/) · [All 150 questions](../../README.md) · [Power of Two →](../../12-bits/143-power-of-two/)
