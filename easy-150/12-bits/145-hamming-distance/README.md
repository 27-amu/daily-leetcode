# 145. Hamming Distance

LeetCode 461 · Easy · Bits · [Solve it on LeetCode](https://leetcode.com/problems/hamming-distance)

## The question

Write two numbers in binary. Return at how many places their bits are **different**.

```text
Input:  x = 1, y = 4
Answer: 2
```

## The idea

1. `x ^ y` (XOR) gives a 1 exactly where the bits are different.
2. Count the 1s in the result, like in *Number of 1 Bits*.

## See it step by step

![Step-by-step picture: Hamming Distance](steps.svg)

<details>
<summary>The same steps as text</summary>

1. XOR puts a 1 where the bits are different.
2. Count the 1s: 2

Answer: 2

</details>

## The code

```python
class Solution:
    def hammingDistance(self, x, y):
        different = x ^ y
        count = 0
        while different > 0:
            count += different % 2
            different //= 2
        return count
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(1)** — a number has at most 32 bits here.
- Memory: **O(1)** — two variables.

## Common mistake

Returning `x ^ y` itself. That is a number like 5. You need to count its 1s.

---

[← Counting Bits](../../12-bits/144-counting-bits/) · [All 150 questions](../../README.md) · [XOR Operation in an Array →](../../12-bits/146-xor-operation-in-an-array/)
