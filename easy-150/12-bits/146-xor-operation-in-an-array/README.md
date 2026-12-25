# 146. XOR Operation in an Array

LeetCode 1486 · Easy · Bits · [Solve it on LeetCode](https://leetcode.com/problems/xor-operation-in-an-array)

## The question

Make the numbers `start`, `start + 2`, `start + 4`, ... until you have `n` numbers. Return the XOR of all of them.

```text
Input:  n = 4, start = 3
Answer: 8
```

## The idea

Number `i` in the row is `start + 2 * i`. Make the numbers one by one and XOR them into the result. You do not need to store the list.

Start with 0, because `0 ^ x = x`.

## See it step by step

![Step-by-step picture: XOR Operation in an Array](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Number 0: 3 + 2 × 0 = 3. Then 0 \^ 3 = 3
2. Number 1: 3 + 2 × 1 = 5. Then 3 \^ 5 = 6
3. Number 2: 3 + 2 × 2 = 7. Then 6 \^ 7 = 1
4. Number 3: 3 + 2 × 3 = 9. Then 1 \^ 9 = 8

Answer: 8

</details>

## The code

```python
class Solution:
    def xorOperation(self, n, start):
        result = 0
        for i in range(n):
            x = start + 2 * i
            result = result ^ x
        return result
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each number.
- Memory: **O(1)** — two variables.

## Common mistake

Adding the numbers instead of using XOR.

---

[← Hamming Distance](../../12-bits/145-hamming-distance/) · [All 150 questions](../../README.md) · [Fibonacci Number →](../../13-dynamic-programming/147-fibonacci-number/)
